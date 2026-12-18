-- Day 6 — SELECT, WHERE, ORDER BY, GROUP BY, HAVING.
-- Run with: psql -h 127.0.0.1 -U fde -d fde_practice -f day6_queries.sql

-- 1. Basic SELECT + WHERE: all open high-priority tickets.
SELECT title, priority, status
FROM tickets
WHERE status = 'open' AND priority = 'high';

-- 2. WHERE with a date range: tickets created in the last 10 days.
SELECT title, created_at
FROM tickets
WHERE created_at > now() - interval '10 days';

-- 3. ORDER BY, newest first, then by priority as a tiebreaker.
SELECT title, priority, created_at
FROM tickets
ORDER BY created_at DESC, priority ASC
LIMIT 5;

-- 4. WHERE with IS NULL: unassigned tickets.
SELECT title, priority
FROM tickets
WHERE agent_id IS NULL;

-- 5. WHERE with IN: tickets that are either open or in_progress (i.e. not closed).
SELECT title, status
FROM tickets
WHERE status IN ('open', 'in_progress');

-- 6. GROUP BY: how many tickets per status.
SELECT status, COUNT(*) AS ticket_count
FROM tickets
GROUP BY status
ORDER BY ticket_count DESC;

-- 7. GROUP BY two columns: ticket count per agent, per priority.
SELECT agent_id, priority, COUNT(*) AS ticket_count
FROM tickets
WHERE agent_id IS NOT NULL
GROUP BY agent_id, priority
ORDER BY agent_id, priority;

-- 8. HAVING: agents with more than 3 open tickets assigned to them.
SELECT agent_id, COUNT(*) AS open_count
FROM tickets
WHERE status = 'open'
GROUP BY agent_id
HAVING COUNT(*) > 3;

-- 9. Aggregate functions together: average time-to-close, in days, for
--    closed tickets (AVG of a computed interval).
SELECT
    ROUND(AVG(EXTRACT(EPOCH FROM (closed_at - created_at)) / 86400.0), 1) AS avg_days_to_close
FROM tickets
WHERE status = 'closed';

-- 10. GROUP BY with a CASE expression: bucket tickets into "stale" (>7 days
--     old and still open) vs "fresh".
SELECT
    CASE
        WHEN status != 'closed' AND created_at < now() - interval '7 days' THEN 'stale'
        ELSE 'fresh'
    END AS bucket,
    COUNT(*) AS ticket_count
FROM tickets
GROUP BY bucket;
