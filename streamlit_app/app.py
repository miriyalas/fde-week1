"""
FDE Sprint — Week 1 (Day 1-6/7) — one Streamlit UI wired to the real,
already-tested code from each day's folder.

This file does NOT reimplement any day's logic — it imports the actual
functions from day1_python_basics/, day3_csharp_to_python/, day4_async/ and
day5_cli_project/, and runs real SQL from day6_7_postgres/*.sql against a
live Postgres connection. The UI is just a front end over that code.

Run:
    pip install -r requirements.txt
    streamlit run app.py
"""

from __future__ import annotations

import asyncio
import contextlib
import inspect
import io
import re
import sys
import tempfile
from pathlib import Path

import httpx
import pandas as pd
import streamlit as st

# ---------------------------------------------------------------------------
# Wire up imports to each day's real module (no copy-pasted logic).
# ---------------------------------------------------------------------------
WEEK1_ROOT = Path(__file__).resolve().parent.parent
DAY1 = WEEK1_ROOT / "day1_python_basics"
DAY2 = WEEK1_ROOT / "day2_notes"
DAY3 = WEEK1_ROOT / "day3_csharp_to_python"
DAY4 = WEEK1_ROOT / "day4_async"
DAY5 = WEEK1_ROOT / "day5_cli_project"
DAY6_7 = WEEK1_ROOT / "day6_7_postgres"

for p in (DAY1, DAY3, DAY4, DAY5):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import async_fetch          # noqa: E402  (day4_async/async_fetch.py)
import fetch_to_csv          # noqa: E402  (day5_cli_project/fetch_to_csv.py)
import json_csv_utility      # noqa: E402  (day3_csharp_to_python/json_csv_utility.py)
import practice_snippets     # noqa: E402  (day1_python_basics/practice_snippets.py)

st.set_page_config(page_title="FDE Sprint — Week 1", layout="wide")
st.title("FDE Sprint — Week 1")
st.caption(
    "One UI over the real Day 1-7 code — every button below calls the actual "
    "functions in day1_python_basics/, day3_csharp_to_python/, day4_async/, "
    "day5_cli_project/, or runs the real SQL in day6_7_postgres/."
)

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
    [
        "Day 1 — Python basics",
        "Day 2 — C# → Python notes",
        "Day 3 — JSON ⇄ CSV",
        "Day 4 — Async fetch",
        "Day 5 — API → CSV CLI",
        "Day 6/7 — PostgreSQL",
    ]
)

# ---------------------------------------------------------------------------
# Day 1 — run the real practice_snippets.py functions, capture their stdout.
# ---------------------------------------------------------------------------
with tab1:
    st.subheader("Day 1 — 10 Python practice snippets")
    st.write(
        "Picks straight from `practice_snippets.SNIPPETS` and runs the real "
        "function — the output below is its actual `print()` output, captured "
        "live, not a pre-baked string."
    )

    names = [fn.__name__ for fn in practice_snippets.SNIPPETS]
    choice = st.selectbox("Snippet", names, key="day1_choice")
    fn = next(f for f in practice_snippets.SNIPPETS if f.__name__ == choice)

    col_a, col_b = st.columns(2)
    with col_a:
        run_one = st.button("▶ Run this snippet", key="day1_run_one")
    with col_b:
        run_all = st.button("▶▶ Run all 10 snippets", key="day1_run_all")

    with st.expander("Show source"):
        st.code(inspect.getsource(fn), language="python")

    if run_one:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            fn()
        st.code(buf.getvalue() or "(no output)", language="text")

    if run_all:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            practice_snippets.main()
        st.code(buf.getvalue(), language="text")

# ---------------------------------------------------------------------------
# Day 2 — the actual notes file, rendered as markdown.
# ---------------------------------------------------------------------------
with tab2:
    st.subheader("Day 2 — C# → Python concept notes")
    notes_path = DAY2 / "csharp_to_python_notes.md"
    st.markdown(notes_path.read_text(encoding="utf-8"))

# ---------------------------------------------------------------------------
# Day 3 — real json_to_csv()/csv_to_json(), run against an uploaded file or
# the bundled sample_tickets.json.
# ---------------------------------------------------------------------------
with tab3:
    st.subheader("Day 3 — JSON ⇄ CSV converter")
    direction = st.radio(
        "Direction", ["JSON → CSV", "CSV → JSON"], horizontal=True, key="day3_dir"
    )

    sample_json = DAY3 / "sample_tickets.json"
    sample_csv = DAY3 / "out.csv"

    if direction == "JSON → CSV":
        uploaded = st.file_uploader("Upload a JSON file (array of objects)", type=["json"])
        use_sample = st.checkbox("Use the bundled sample_tickets.json instead", value=not uploaded)
        src_bytes = sample_json.read_bytes() if (use_sample or not uploaded) else uploaded.read()

        if st.button("Convert to CSV", key="day3_to_csv"):
            with tempfile.TemporaryDirectory() as tmp:
                src = Path(tmp) / "in.json"
                dst = Path(tmp) / "out.csv"
                src.write_bytes(src_bytes)
                try:
                    count = json_csv_utility.json_to_csv(src, dst)
                    st.success(f"Converted {count} row(s).")
                    df = pd.read_csv(dst)
                    st.dataframe(df, width="stretch")
                    st.download_button(
                        "Download CSV", dst.read_bytes(), file_name="converted.csv", mime="text/csv"
                    )
                except ValueError as exc:
                    st.error(str(exc))
    else:
        uploaded = st.file_uploader("Upload a CSV file", type=["csv"])
        use_sample = st.checkbox("Use the bundled out.csv instead", value=not uploaded)
        src_bytes = sample_csv.read_bytes() if (use_sample or not uploaded) else uploaded.read()

        if st.button("Convert to JSON", key="day3_to_json"):
            with tempfile.TemporaryDirectory() as tmp:
                src = Path(tmp) / "in.csv"
                dst = Path(tmp) / "out.json"
                src.write_bytes(src_bytes)
                count = json_csv_utility.csv_to_json(src, dst)
                st.success(f"Converted {count} row(s).")
                st.json(dst.read_text(encoding="utf-8"))
                st.download_button(
                    "Download JSON", dst.read_bytes(), file_name="converted.json", mime="application/json"
                )

# ---------------------------------------------------------------------------
# Day 4 — real async_fetch.fetch_all(), timed exactly like the CLI version.
# ---------------------------------------------------------------------------
with tab4:
    st.subheader("Day 4 — concurrent async fetch (asyncio + httpx + Pydantic)")
    st.write(
        "Calls the real `async_fetch.fetch_all()` against "
        f"`{', '.join(async_fetch.URLS)}` and reports wall-clock time, "
        "proving the three requests ran concurrently rather than one after another."
    )
    st.caption(
        "Needs outbound internet access to httpbin.org. If your network blocks "
        "it (as this build sandbox's did), you'll see a clear error below — the "
        "function itself was verified correct against a local mock server."
    )

    if st.button("▶ Fetch 3 URLs concurrently", key="day4_run"):
        import time

        start = time.perf_counter()
        try:
            results = asyncio.run(async_fetch.fetch_all(async_fetch.URLS))
            total_s = time.perf_counter() - start
            df = pd.DataFrame([r.model_dump() for r in results])
            st.dataframe(df, width="stretch")
            slowest = max(r.elapsed_ms for r in results)
            st.success(
                f"Total wall time: {total_s:.2f}s — slowest single call: {slowest / 1000:.2f}s "
                "(a sequential run would take roughly the SUM of all three instead)"
            )
        except httpx.HTTPError as exc:
            st.error(f"Network request failed: {exc}")

# ---------------------------------------------------------------------------
# Day 5 — real fetch_to_csv.fetch_records()/write_csv(), run live.
# ---------------------------------------------------------------------------
with tab5:
    st.subheader("Day 5 — weekend project: API → CSV CLI")
    st.write(
        "Calls the real `fetch_to_csv.fetch_records()` / `write_csv()` against "
        "the live JSONPlaceholder API."
    )

    endpoint = st.selectbox(
        "Endpoint", sorted(fetch_to_csv.ENDPOINT_FIELDS), key="day5_endpoint"
    )
    limit = st.number_input("Limit (0 = all)", min_value=0, max_value=200, value=10, key="day5_limit")

    if st.button("▶ Fetch & convert", key="day5_run"):
        try:
            records = fetch_to_csv.fetch_records(endpoint, limit or None)
            fields = fetch_to_csv.ENDPOINT_FIELDS[endpoint]
            rows = [
                {f: fetch_to_csv.flatten_lookup(r, f) for f in fields} for r in records
            ]
            df = pd.DataFrame(rows, columns=fields)
            st.success(f"Fetched {len(records)} row(s) from /{endpoint}.")
            st.dataframe(df, width="stretch")

            with tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / f"{endpoint}.csv"
                fetch_to_csv.write_csv(records, fields, out)
                st.download_button(
                    "Download CSV", out.read_bytes(), file_name=f"{endpoint}.csv", mime="text/csv"
                )
        except httpx.HTTPError as exc:
            st.error(f"Network request failed: {exc}")

# ---------------------------------------------------------------------------
# Day 6/7 — real SQL from day6_queries.sql / day7_queries.sql, run against a
# live Postgres connection via psycopg2.
# ---------------------------------------------------------------------------
QUERY_MARKER = re.compile(r"^-- (\d+)\.\s*(.+)$", re.MULTILINE)


def parse_queries(sql_path: Path) -> list[tuple[str, str]]:
    """Split a day6/day7 .sql file into (title, runnable_sql) pairs using the
    file's own '-- N. <title>' comment markers — no logic duplicated, this
    just extracts what's already in the file."""
    text = sql_path.read_text(encoding="utf-8")
    matches = list(QUERY_MARKER.finditer(text))
    out = []
    for i, m in enumerate(matches):
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[start:end]
        sql = "\n".join(
            ln for ln in block.splitlines() if not ln.strip().startswith("--")
        ).strip()
        out.append((f"{m.group(1)}. {m.group(2).strip()}", sql))
    return out


with tab6:
    st.subheader("Day 6/7 — PostgreSQL (support-tickets schema)")

    with st.expander("Connection settings", expanded=False):
        c1, c2, c3 = st.columns(3)
        host = c1.text_input("Host", "127.0.0.1", key="pg_host")
        port = c2.text_input("Port", "5432", key="pg_port")
        dbname = c3.text_input("Database", "fde_practice", key="pg_db")
        c4, c5 = st.columns(2)
        user = c4.text_input("User", "fde", key="pg_user")
        password = c5.text_input("Password", "fde_sprint", type="password", key="pg_pass")

    def get_conn():
        import psycopg2

        return psycopg2.connect(
            host=host, port=port, dbname=dbname, user=user, password=password
        )

    def get_engine():
        from sqlalchemy import create_engine

        return create_engine(
            f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{dbname}"
        )

    st.caption(
        "Start Postgres first with `docker compose up -d` inside day6_7_postgres/ "
        "(or point the fields above at your own instance)."
    )

    if st.button("⚙ Create schema + load seed data", key="pg_setup"):
        try:
            conn = get_conn()
            with conn, conn.cursor() as cur:
                cur.execute((DAY6_7 / "schema.sql").read_text(encoding="utf-8"))
                cur.execute((DAY6_7 / "seed_data.sql").read_text(encoding="utf-8"))
            conn.close()
            st.success("Schema created and seed data loaded (3 agents, 20 tickets, 7 comments).")
        except Exception as exc:  # noqa: BLE001 - surfacing any psycopg2/connection error to the UI
            st.error(f"Setup failed: {exc}")

    day = st.radio("Query set", ["Day 6 (SELECT/GROUP BY/HAVING)", "Day 7 (JOINs/UPDATE/DELETE/UPSERT)"], key="pg_day")
    sql_file = DAY6_7 / ("day6_queries.sql" if day.startswith("Day 6") else "day7_queries.sql")
    queries = parse_queries(sql_file)
    titles = [t for t, _ in queries]
    picked = st.selectbox("Query", titles, key="pg_query_choice")
    sql = dict(queries)[picked]

    st.code(sql, language="sql")
    if day.startswith("Day 7"):
        st.caption(
            "Day 7 queries UPDATE/DELETE/INSERT real rows — running one twice in a "
            "row can give different results the second time (e.g. a reassignment "
            "that already happened has nothing left to reassign). Use "
            "'Create schema + load seed data' above to reset."
        )

    if st.button("▶ Run this query", key="pg_run_query"):
        try:
            engine = get_engine()
            with engine.begin() as cx:  # commits automatically on success, incl. RETURNING rows
                df = pd.read_sql(sql, cx)
            st.dataframe(df, width="stretch")
        except Exception as exc:  # noqa: BLE001
            st.error(f"Query failed: {exc}")

    with st.expander("Run custom SQL"):
        custom_sql = st.text_area("SQL", "SELECT * FROM tickets LIMIT 10;", key="pg_custom_sql")
        if st.button("▶ Run custom SQL", key="pg_run_custom"):
            try:
                engine = get_engine()
                with engine.begin() as cx:
                    df = pd.read_sql(custom_sql, cx)
                st.dataframe(df, width="stretch")
            except Exception as exc:  # noqa: BLE001
                st.error(f"Query failed: {exc}")
