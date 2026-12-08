"""Expense tracker backed by SQLite.

    python expenses.py add 249.50 food "lunch with team" --date 2026-12-08
    python expenses.py list --month 2026-12 [--category food]
    python expenses.py summary --month 2026-12
    python expenses.py budget food 5000
    python expenses.py export expenses.csv
    python expenses.py delete 3

The database defaults to ./expenses.db; override with --db.
Amounts are stored as integer paise/cents to avoid floating point errors.
"""

from __future__ import annotations

import argparse
import csv
import sqlite3
import sys
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    spent_on TEXT NOT NULL,
    category TEXT NOT NULL,
    amount_cents INTEGER NOT NULL CHECK (amount_cents > 0),
    note TEXT NOT NULL DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_expenses_date ON expenses (spent_on);
CREATE TABLE IF NOT EXISTS budgets (
    category TEXT PRIMARY KEY,
    monthly_cents INTEGER NOT NULL CHECK (monthly_cents > 0)
);
"""


class ExpenseError(Exception):
    pass


def to_cents(amount: str | Decimal) -> int:
    try:
        value = Decimal(str(amount)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except InvalidOperation:
        raise ExpenseError(f"invalid amount: {amount!r}") from None
    if value <= 0:
        raise ExpenseError("amount must be positive")
    return int(value * 100)


def fmt(cents: int) -> str:
    return f"{Decimal(cents) / 100:,.2f}"


def month_range(month: str) -> tuple[str, str]:
    """'2026-12' -> ('2026-12-01', '2027-01-01'), a half-open interval."""
    try:
        start = date.fromisoformat(f"{month}-01")
    except ValueError:
        raise ExpenseError(f"month must look like YYYY-MM, got {month!r}") from None
    end = date(start.year + start.month // 12, start.month % 12 + 1, 1)
    return start.isoformat(), end.isoformat()


@dataclass(frozen=True)
class Expense:
    id: int
    spent_on: date
    category: str
    amount_cents: int
    note: str


class ExpenseDB:
    def __init__(self, path: str | Path = "expenses.db"):
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(SCHEMA)

    def close(self) -> None:
        self.conn.close()

    @contextmanager
    def transaction(self) -> Iterator[sqlite3.Connection]:
        with self.conn:  # commits on success, rolls back on error
            yield self.conn

    def add(self, amount: str | Decimal, category: str, note: str = "", spent_on: date | None = None) -> int:
        category = category.strip().lower()
        if not category:
            raise ExpenseError("category is required")
        with self.transaction() as conn:
            cur = conn.execute(
                "INSERT INTO expenses (spent_on, category, amount_cents, note) VALUES (?, ?, ?, ?)",
                ((spent_on or date.today()).isoformat(), category, to_cents(amount), note),
            )
        return cur.lastrowid

    def delete(self, expense_id: int) -> None:
        with self.transaction() as conn:
            if conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,)).rowcount == 0:
                raise ExpenseError(f"no expense with id {expense_id}")

    def list(self, month: str | None = None, category: str | None = None) -> list[Expense]:
        sql, params = "SELECT * FROM expenses WHERE 1=1", []
        if month:
            sql += " AND spent_on >= ? AND spent_on < ?"
            params += month_range(month)
        if category:
            sql += " AND category = ?"
            params.append(category.lower())
        rows = self.conn.execute(sql + " ORDER BY spent_on, id", params)
        return [
            Expense(r["id"], date.fromisoformat(r["spent_on"]), r["category"], r["amount_cents"], r["note"])
            for r in rows
        ]

    def set_budget(self, category: str, amount: str | Decimal) -> None:
        with self.transaction() as conn:
            conn.execute(
                "INSERT INTO budgets (category, monthly_cents) VALUES (?, ?) "
                "ON CONFLICT(category) DO UPDATE SET monthly_cents = excluded.monthly_cents",
                (category.lower(), to_cents(amount)),
            )

    def summary(self, month: str) -> list[tuple[str, int, int | None]]:
        """(category, spent, budget) for the month, largest spend first."""
        start, end = month_range(month)
        rows = self.conn.execute(
            """
            SELECT c.category, COALESCE(s.spent, 0) AS spent, b.monthly_cents AS budget
            FROM (SELECT category FROM expenses WHERE spent_on >= :s AND spent_on < :e
                  UNION SELECT category FROM budgets) AS c
            LEFT JOIN (SELECT category, SUM(amount_cents) AS spent FROM expenses
                       WHERE spent_on >= :s AND spent_on < :e GROUP BY category) AS s USING (category)
            LEFT JOIN budgets AS b USING (category)
            ORDER BY spent DESC, c.category
            """,
            {"s": start, "e": end},
        )
        return [(r["category"], r["spent"], r["budget"]) for r in rows]

    def export_csv(self, path: Path) -> int:
        expenses = self.list()
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["id", "date", "category", "amount", "note"])
            for e in expenses:
                writer.writerow([e.id, e.spent_on.isoformat(), e.category, f"{e.amount_cents / 100:.2f}", e.note])
        return len(expenses)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="expenses", description="Track spending in a local SQLite file.")
    parser.add_argument("--db", default="expenses.db")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add")
    add.add_argument("amount")
    add.add_argument("category")
    add.add_argument("note", nargs="?", default="")
    add.add_argument("--date", type=date.fromisoformat)

    ls = sub.add_parser("list")
    ls.add_argument("--month")
    ls.add_argument("--category")

    summary = sub.add_parser("summary")
    summary.add_argument("--month", default=date.today().strftime("%Y-%m"))

    budget = sub.add_parser("budget")
    budget.add_argument("category")
    budget.add_argument("amount")

    export = sub.add_parser("export")
    export.add_argument("path", type=Path)

    delete = sub.add_parser("delete")
    delete.add_argument("id", type=int)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    db = ExpenseDB(args.db)
    try:
        if args.command == "add":
            new_id = db.add(args.amount, args.category, args.note, args.date)
            print(f"added expense {new_id}")
        elif args.command == "list":
            expenses = db.list(args.month, args.category)
            for e in expenses:
                print(f"{e.id:>4}  {e.spent_on}  {e.category:<12} {fmt(e.amount_cents):>12}  {e.note}")
            print(f"{len(expenses)} expense(s), total {fmt(sum(e.amount_cents for e in expenses))}")
        elif args.command == "summary":
            rows = db.summary(args.month)
            print(f"{'category':<12} {'spent':>12} {'budget':>12}  status")
            for category, spent, budget in rows:
                status = "" if budget is None else ("OVER" if spent > budget else f"{spent * 100 // budget}%")
                budget_text = fmt(budget) if budget else "-"
                print(f"{category:<12} {fmt(spent):>12} {budget_text:>12}  {status}")
            print(f"{'total':<12} {fmt(sum(r[1] for r in rows)):>12}")
        elif args.command == "budget":
            db.set_budget(args.category, args.amount)
            print(f"budget for {args.category.lower()} set to {fmt(to_cents(args.amount))}")
        elif args.command == "export":
            print(f"exported {db.export_csv(args.path)} expense(s) to {args.path}")
        elif args.command == "delete":
            db.delete(args.id)
            print(f"deleted expense {args.id}")
    except ExpenseError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
