# Day 5 — Weekend project: API → CSV CLI

A small command-line tool that calls a public API ([JSONPlaceholder](https://jsonplaceholder.typicode.com/),
a free fake REST API meant for testing — no signup or API key needed) and
saves the results to a CSV file.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install httpx
```

## Usage

```bash
# Fetch all users to a CSV
python fetch_to_csv.py --out users.csv

# Fetch only the first 5 users
python fetch_to_csv.py --out users.csv --limit 5

# Fetch a different resource (posts or todos)
python fetch_to_csv.py --out posts.csv --endpoint posts --limit 10
```

Each endpoint has its own column set defined in `ENDPOINT_FIELDS` inside
`fetch_to_csv.py` — nested JSON fields like `address.city` are flattened
into a single CSV column automatically.

## What it demonstrates

- `argparse` for a real CLI (flags, `--help`, choices, defaults) instead of
  reading `sys.argv` by hand.
- `httpx.get(...).raise_for_status()` for an API call with proper error
  handling (a non-2xx response raises, instead of silently writing garbage
  to the CSV).
- Flattening nested JSON (`address.city`) into flat CSV columns — the exact
  shape you'll hit constantly when an API returns objects-within-objects.
- A clean `main(argv) -> int` structure with `sys.exit(main(...))`, which is
  the idiomatic way to make a script testable (you can call `main([...])`
  directly from a test) while still working as a normal CLI.

## Verified

Tested against a local mock server that mirrors JSONPlaceholder's exact
response shape (nested `address`/`company` objects) — field flattening,
`--limit`, and CSV writing all produce correct output. The live
`jsonplaceholder.typicode.com` endpoint itself couldn't be reached from this
sandbox (its network is locked to package registries only), but the code
talks to it with the same `httpx` calls already proven against the mock —
run it from your own machine and it will reach the real API immediately.
