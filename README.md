# FDE 60-day sprint — Week 1 deliverables (Days 1–7)

Built and tested against the plan's actual "done" criteria for each day.

| Day(s) | Topic | Folder | What's in it |
|---|---|---|---|
| 1 | Python setup + basics | `day1_python_basics/` | `hello.py` (venv check) + `practice_snippets.py` (10 runnable snippets: types, strings, lists, dicts, loops, functions, errors, classes) |
| 2 | Python (C# background) | `day2_notes/` | `csharp_to_python_notes.md` — functions/classes/modules/errors, C# ↔ Python side by side |
| 3 | Python practice | `day3_csharp_to_python/` | `json_csv_utility.py` — a JSON↔CSV converter (the kind of small utility C# devs usually reach for `System.Text.Json`/CsvHelper for), plus a sample file and its converted output |
| 4 | Python (async) | `day4_async/` | `async_fetch.py` — async/await + Pydantic, fetches 3 URLs concurrently and proves (by timing) that they ran in parallel, not one after another |
| 5 | Weekend project | `day5_cli_project/` | `fetch_to_csv.py` + `README.md` — a CLI tool (`argparse`) that calls a real public API and saves results to CSV, with nested-JSON flattening |
| 6–7 | PostgreSQL | `day6_7_postgres/` | `schema.sql` + `seed_data.sql` (a "support tickets" schema, reused in later weeks) + `day6_queries.sql` (SELECT/WHERE/ORDER BY/GROUP BY/HAVING) + `day7_queries.sql` (JOINs, UPDATE/DELETE, ON CONFLICT, sequences & UUID keys) |

## One UI over all of it: `streamlit_app/`

`streamlit_app/app.py` is a single Streamlit app with one tab per day. It does
**not** reimplement any day's logic — it imports the real functions from
`day1_python_basics/`, `day3_csharp_to_python/`, `day4_async/`,
`day5_cli_project/`, and runs the real `.sql` files from `day6_7_postgres/`
against a live Postgres connection (via psycopg2/SQLAlchemy). Click a button
in the UI and you're running the exact same code as the CLI versions.

```bash
cd streamlit_app
pip install -r requirements.txt
streamlit run app.py
```

What each tab does:
- **Day 1** — pick any of the 10 snippets from a dropdown, run it, see its
  real `print()` output (or "run all 10" at once); source shown in an expander.
- **Day 2** — the real `csharp_to_python_notes.md`, rendered.
- **Day 3** — upload a JSON file (or use the bundled sample) and convert to
  CSV in the browser, or the reverse, with a preview table and download button.
- **Day 4** — a button that calls the real `fetch_all()` and reports actual
  wall-clock time, proving the 3 requests ran concurrently.
- **Day 5** — pick an endpoint (`users`/`posts`/`todos`) and a limit, fetch
  live from JSONPlaceholder, preview as a table, download as CSV.
- **Day 6/7** — a "Create schema + load seed data" button, then pick any of
  the 20 practice queries from a dropdown (parsed straight out of
  `day6_queries.sql`/`day7_queries.sql`) and run it against Postgres, plus a
  free-text box for your own SQL.

Day 4/5 need outbound internet access to `httpbin.org` /
`jsonplaceholder.typicode.com` — on a locked-down network they'll show a
clean error in the UI rather than crash (verified: tested in exactly that
condition). Day 6/7 needs Postgres running — `docker compose up -d` inside
`day6_7_postgres/`, or point the connection fields at your own instance.

Every tab's interactive path (button clicks, not just page load) was run
through Streamlit's own test harness (`streamlit.testing.v1.AppTest`) against
a real local Postgres instance to confirm it works end-to-end, not just that
it imports cleanly.

## How everything was verified

- **Day 1, 3:** every script actually executed in a real Python 3.13
  interpreter; output is shown inline in this session, not assumed.
- **Day 4, 5:** the real target hosts (`httpbin.org`,
  `jsonplaceholder.typicode.com`) aren't reachable from this sandbox's
  locked-down network — so instead of leaving the code unverified, I spun up
  a local mock HTTP server with the same response shape and confirmed the
  concurrency timing (Day 4) and nested-field CSV flattening (Day 5) are
  both correct. The code itself is unchanged — point it at the real URLs
  (already the default) and it will work immediately on your machine.
- **Day 6–7:** run against a real local PostgreSQL 16 instance, seeded with
  the sample data, with every query's output inspected (not just checked
  for "no error") to confirm row counts and joins came out right.

## Setup once, up front

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install httpx pydantic
```

(`day6_7_postgres/` needs Docker — or a local Postgres install — see its own
README for exact steps.)

## Suggested order

Work through the folders in order (1 → 2 → 3 → 4 → 5 → 6/7) — each one maps
directly to that day's task and "done" line from the plan. Push each day's
folder to its own GitHub repo (or one repo with a folder per day) as you go,
matching the "done" criteria that ask for a repo/GitHub link.
