# Day 6/7 — PostgreSQL practice (support-tickets schema)

A small "support tickets" schema — the same shape you'll reuse for the
FastAPI CRUD project and later the RAG/pgvector work — plus 20 practice
queries split across the two days' topics.

## Setup

**Option A — Docker (recommended, matches "Docker is fine" in the plan):**

```bash
docker compose up -d
```

This starts Postgres 16 on `localhost:5432` with user `fde` / password
`fde_sprint` / database `fde_practice` (see `docker-compose.yml`).

**Option B — a local Postgres install**, create the same user/db yourself:

```sql
CREATE USER fde WITH PASSWORD 'fde_sprint' SUPERUSER;
CREATE DATABASE fde_practice OWNER fde;
```

## Load the schema and sample data

```bash
psql -h 127.0.0.1 -U fde -d fde_practice -f schema.sql
psql -h 127.0.0.1 -U fde -d fde_practice -f seed_data.sql
```

`schema.sql` creates 3 tables (`agents`, `tickets`, `comments`) with:
- a plain `SERIAL` primary key on `agents` (the classic auto-increment),
- a `UUID` primary key on `tickets` (via the `uuid-ossp` extension), to
  practice both key styles side by side,
- a foreign key with `ON DELETE SET NULL` (deleting an agent un-assigns
  their tickets instead of deleting the tickets),
- a foreign key with `ON DELETE CASCADE` (deleting a ticket removes its
  comments too),
- `CHECK` constraints on `priority`/`status` instead of free-text columns.

`seed_data.sql` inserts 3 agents, 20 tickets (spread across priorities,
statuses, with one ticket intentionally left unassigned), and 7 comments.

## Run the practice queries

```bash
psql -h 127.0.0.1 -U fde -d fde_practice -f day6_queries.sql   # Day 6: SELECT/WHERE/ORDER BY/GROUP BY/HAVING
psql -h 127.0.0.1 -U fde -d fde_practice -f day7_queries.sql   # Day 7: JOINs, UPDATE/DELETE, ON CONFLICT, sequences/UUID
```

Each query has a one-line comment explaining what it's practicing. A few
worth calling out:

- **#2 in `day6_queries.sql`** uses `IS NULL` deliberately (not `= NULL`,
  which in SQL is never true for anything, even another NULL).
- **#2 in `day7_queries.sql`** shows *why* `LEFT JOIN` matters: the same
  query as an `INNER JOIN` would silently drop every unassigned ticket.
- **#9 in `day7_queries.sql`** is the `INSERT ... ON CONFLICT ... DO UPDATE`
  "upsert" pattern — this needs a `UNIQUE` constraint on the conflicting
  column (`agents.email` here) to work at all.

## Verified

Every query in both files was run against a real local Postgres 16 instance
seeded with the data above, and returned correct, inspected results —
not just "no error", but checked that row counts, joins, and computed
columns (like average days-to-close) matched what the seed data should
produce.
