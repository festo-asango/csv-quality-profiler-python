"""Command-line CSV data-quality profiler."""

import csv
import json
import sys
from statistics import mean


def profile(path: str) -> dict:
    """Return row counts, missing values, duplicates and numeric ranges for a CSV file."""
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("CSV must include a header row")
        columns = list(reader.fieldnames)
        rows = list(reader)

    def cell(row: dict, name: str) -> str:
        # Short rows give None for absent cells; treat them as empty.
        return (row.get(name) or "").strip()

    missing = {}
    numeric = {}
    for name in columns:
        values = [cell(row, name) for row in rows]
        missing[name] = sum(value == "" for value in values)
        numbers = []
        for value in values:
            if not value:
                continue
            try:
                numbers.append(float(value))
            except ValueError:
                numbers = []
                break
        if numbers:
            numeric[name] = {
                "min": min(numbers),
                "max": max(numbers),
                "mean": round(mean(numbers), 6),
            }

    unique_rows = {tuple(cell(row, name) for name in columns) for row in rows}
    return {
        "rows": len(rows),
        "columns": columns,
        "missing": missing,
        "duplicate_rows": len(rows) - len(unique_rows),
        "numeric": numeric,
    }


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python -m csv_profiler.cli FILE.csv", file=sys.stderr)
        return 2
    try:
        print(json.dumps(profile(sys.argv[1]), indent=2))
        return 0
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
