"""Structured text formats with the csv and json modules."""

import csv
import json
import tempfile
from pathlib import Path

EMPLOYEES = [
    {"name": "Tony", "dept": "R&D", "salary": 250000},
    {"name": "Pepper", "dept": "Management", "salary": 180000},
    {"name": "Peter", "dept": "R&D", "salary": 40000},
]


def main() -> None:
    folder = Path(tempfile.mkdtemp())

    csv_path = folder / "employees.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:  # newline="" for csv
        writer = csv.DictWriter(f, fieldnames=["name", "dept", "salary"])
        writer.writeheader()
        writer.writerows(EMPLOYEES)
    print(csv_path.read_text(encoding="utf-8"))

    with open(csv_path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    by_dept: dict[str, int] = {}
    for row in rows:  # csv gives strings back, so convert
        by_dept[row["dept"]] = by_dept.get(row["dept"], 0) + int(row["salary"])
    print(by_dept)

    json_path = folder / "employees.json"
    json_path.write_text(json.dumps(EMPLOYEES, indent=2), encoding="utf-8")
    loaded = json.loads(json_path.read_text(encoding="utf-8"))
    print(loaded == EMPLOYEES, json.dumps(loaded[0], sort_keys=True))

    # Objects json does not know need a converter
    from datetime import date

    print(json.dumps({"when": date(2026, 12, 8)}, default=str))


if __name__ == "__main__":
    main()
