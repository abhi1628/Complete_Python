# Expense Tracker

Records spending in a local SQLite database and compares each month against budgets. Standard library only.

```
python expenses.py add 249.50 food lunch --date 2026-12-08
python expenses.py add 1200 travel flight --date 2026-12-05
python expenses.py add 80 food tea --date 2026-12-09
python expenses.py budget food 300
python expenses.py summary --month 2026-12
python expenses.py list --month 2026-12
```

```
category            spent       budget  status
travel           1,200.00            -
food               329.50       300.00  OVER
total            1,529.50

   2  2026-12-05  travel           1,200.00  flight
   1  2026-12-08  food               249.50  lunch
   3  2026-12-09  food                80.00  tea
3 expense(s), total 1,529.50
```

Other commands: `list --category food`, `export expenses.csv`, `delete ID`. The database is `./expenses.db` unless you pass `--db PATH`.

## Design notes

- Amounts are parsed with `Decimal` and stored as integer cents, so totals never pick up floating point errors (`0.1 * 3` is exactly `0.30`).
- Every query uses `?` or named placeholders; user input is never formatted into SQL.
- Writes run inside `with connection:`, which commits on success and rolls back on error.
- Month filtering uses a half-open range (`>= 2026-12-01 AND < 2027-01-01`) on ISO dates, which works with the index.
- The summary is one SQL query that joins spending with budgets, including budgeted categories with no spending yet.

```
pytest test_expenses.py
```
