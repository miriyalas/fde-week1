"""Day 3 - JSON/CSV conversion utility (a classic small C# utility, rewritten in Python).

In C# this is typically: System.Text.Json (or Newtonsoft.Json) to parse JSON,
and a hand-rolled loop or CsvHelper to write CSV. Python's standard library
covers both with no extra dependencies: `json` and `csv`.

Usage:
    python json_csv_utility.py to-csv   tickets.json tickets.csv
    python json_csv_utility.py to-json  tickets.csv  tickets.json
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Any


def json_to_csv(json_path: Path, csv_path: Path) -> int:
    """Convert a JSON array of flat objects into a CSV file.

    Returns the number of rows written. Raises ValueError if the JSON root
    isn't a non-empty list of objects (a flat-file converter can't guess a
    column layout from anything else).
    """
    data: Any = json.loads(json_path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not data:
        raise ValueError("expected a non-empty JSON array of objects")
    if not all(isinstance(row, dict) for row in data):
        raise ValueError("every item in the JSON array must be an object")

    # Union of all keys, in first-seen order, so a row missing a field
    # doesn't crash the whole conversion.
    fieldnames: list[str] = []
    for row in data:
        for key in row:
            if key not in fieldnames:
                fieldnames.append(key)

    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for row in data:
            writer.writerow(row)

    return len(data)


def csv_to_json(csv_path: Path, json_path: Path) -> int:
    """Convert a CSV file into a JSON array of objects. Returns the row count."""
    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    json_path.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    return len(rows)


def main(argv: list[str]) -> int:
    if len(argv) != 4 or argv[1] not in ("to-csv", "to-json"):
        print(__doc__)
        return 1

    mode, src, dst = argv[1], Path(argv[2]), Path(argv[3])
    if mode == "to-csv":
        count = json_to_csv(src, dst)
    else:
        count = csv_to_json(src, dst)

    print(f"Wrote {count} row(s) to {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
