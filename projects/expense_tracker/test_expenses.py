import csv
from datetime import date
from decimal import Decimal

import pytest
from expenses import ExpenseDB, ExpenseError, fmt, main, month_range, to_cents


@pytest.fixture
def db():
    database = ExpenseDB(":memory:")
    yield database
    database.close()


@pytest.mark.parametrize(
    ("amount", "cents"),
    [("10", 1000), ("0.1", 10), ("19.999", 2000), (Decimal("2.345"), 235), ("1e2", 10000)],
)
def test_to_cents(amount, cents):
    assert to_cents(amount) == cents


@pytest.mark.parametrize("amount", ["0", "-5", "abc", ""])
def test_invalid_amounts(amount):
    with pytest.raises(ExpenseError):
        to_cents(amount)


def test_no_float_rounding_errors(db):
    for _ in range(3):
        db.add("0.10", "misc", spent_on=date(2026, 1, 1))
    assert sum(e.amount_cents for e in db.list()) == 30  # 0.1 * 3 is 0.30000000000000004 as floats


@pytest.mark.parametrize(
    ("month", "expected"),
    [("2026-12", ("2026-12-01", "2027-01-01")), ("2026-02", ("2026-02-01", "2026-03-01"))],
)
def test_month_range(month, expected):
    assert month_range(month) == expected


def test_bad_month():
    with pytest.raises(ExpenseError):
        month_range("December")


def test_list_filters_by_month_and_category(db):
    db.add("100", "Food", "lunch", date(2026, 11, 30))
    db.add("200", "food", "dinner", date(2026, 12, 1))
    db.add("300", "travel", "cab", date(2026, 12, 31))
    db.add("400", "food", "party", date(2027, 1, 1))
    assert [e.note for e in db.list("2026-12")] == ["dinner", "cab"]
    assert [e.note for e in db.list("2026-12", "FOOD")] == ["dinner"]
    assert len(db.list()) == 4


def test_summary_with_budgets(db):
    db.add("700", "food", spent_on=date(2026, 12, 2))
    db.add("400", "food", spent_on=date(2026, 12, 9))
    db.add("50", "books", spent_on=date(2026, 12, 3))
    db.set_budget("food", "1000")
    db.set_budget("rent", "15000")
    db.set_budget("food", "1000.50")  # upsert
    assert db.summary("2026-12") == [
        ("food", 110000, 100050),
        ("books", 5000, None),
        ("rent", 0, 1500000),
    ]


def test_delete(db):
    expense_id = db.add("5", "misc")
    db.delete(expense_id)
    assert db.list() == []
    with pytest.raises(ExpenseError):
        db.delete(expense_id)


def test_export_csv(db, tmp_path):
    db.add("12.5", "food", "tea, biscuits", date(2026, 12, 8))
    out = tmp_path / "out.csv"
    assert db.export_csv(out) == 1
    rows = list(csv.reader(out.open(encoding="utf-8")))
    assert rows[1] == ["1", "2026-12-08", "food", "12.50", "tea, biscuits"]


def test_cli_round_trip(tmp_path, capsys):
    path = str(tmp_path / "e.db")
    assert main(["--db", path, "add", "249.50", "food", "lunch", "--date", "2026-12-08"]) == 0
    assert main(["--db", path, "budget", "food", "200"]) == 0
    assert main(["--db", path, "summary", "--month", "2026-12"]) == 0
    out = capsys.readouterr().out
    assert "food" in out and "249.50" in out and "OVER" in out


def test_cli_error_exit_code(tmp_path, capsys):
    assert main(["--db", str(tmp_path / "e.db"), "add", "-3", "food"]) == 1
    assert "amount must be positive" in capsys.readouterr().err


def test_fmt():
    assert fmt(123456789) == "1,234,567.89"
