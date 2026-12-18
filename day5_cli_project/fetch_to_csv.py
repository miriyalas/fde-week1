#!/usr/bin/env python3
"""Day 5 weekend project - CLI that calls a public API and saves results to CSV.

Uses the free, no-auth JSONPlaceholder API (a fake REST API for testing) to
fetch a list of users, and writes the fields you asked for to a CSV file.

Usage:
    python fetch_to_csv.py --out users.csv
    python fetch_to_csv.py --out users.csv --limit 5
    python fetch_to_csv.py --out users.csv --endpoint posts
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

import httpx

API_BASE = "https://jsonplaceholder.typicode.com"

# Which flat columns to pull out of each record, per endpoint. Nested fields
# use dotted paths (e.g. "address.city") resolved by `flatten_lookup` below.
ENDPOINT_FIELDS: dict[str, list[str]] = {
    "users": ["id", "name", "username", "email", "address.city", "company.name"],
    "posts": ["id", "userId", "title"],
    "todos": ["id", "userId", "title", "completed"],
}


def flatten_lookup(record: dict, dotted_path: str) -> object:
    """Resolve 'address.city' against a nested dict, or '' if any part is missing."""
    value: object = record
    for part in dotted_path.split("."):
        if not isinstance(value, dict) or part not in value:
            return ""
        value = value[part]
    return value


def fetch_records(endpoint: str, limit: int | None) -> list[dict]:
    url = f"{API_BASE}/{endpoint}"
    response = httpx.get(url, timeout=10.0)
    response.raise_for_status()
    records = response.json()
    if not isinstance(records, list):
        raise ValueError(f"expected a JSON array from {url}, got {type(records).__name__}")
    return records[:limit] if limit else records


def write_csv(records: list[dict], fields: list[str], out_path: Path) -> None:
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(fields)
        for record in records:
            writer.writerow([flatten_lookup(record, field) for field in fields])


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path, help="CSV file to write")
    parser.add_argument(
        "--endpoint",
        default="users",
        choices=sorted(ENDPOINT_FIELDS),
        help="which JSONPlaceholder endpoint to fetch (default: users)",
    )
    parser.add_argument("--limit", type=int, default=None, help="only fetch the first N records")
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    try:
        records = fetch_records(args.endpoint, args.limit)
    except httpx.HTTPError as exc:
        print(f"error fetching {args.endpoint}: {exc}", file=sys.stderr)
        return 1

    fields = ENDPOINT_FIELDS[args.endpoint]
    write_csv(records, fields, args.out)
    print(f"Wrote {len(records)} row(s) from /{args.endpoint} to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
