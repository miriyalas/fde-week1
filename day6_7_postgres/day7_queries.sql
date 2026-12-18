-- Day 7 — constraints, joins, update/delete, ON CONFLICT, sequences, UUID keys.
-- Run with: psql -h 127.0.0.1 -U fde -d fde_practice -f day7_queries.sql

-- 1. INNER JOIN: every ticket with its agent's name.
SELECT t.title, t.priority, a.name AS agent_name
FROM tickets t
JOIN agents a ON a.id = t.agent_id
ORDER BY t.created_at DESC
LIMIT 5;

-- 2. LEFT JOIN: every ticket, including unassigned ones (agent_name is NULL
--    for those) — INNER JOIN above would have silently dropped them.
SELECT t.title, a.name AS agent_name
FROM tickets t
LEFT JOIN agents a ON a.id = t.agent_id
WHERE a.id IS NULL;

-- 3. JOIN + GROUP BY: ticket count per agent, by name instead of raw ID.
SELECT a.name, COUNT(t.id) AS ticket_count
FROM agents a
LEFT JOIN tickets t ON t.agent_id = a.id
GROUP BY a.name
ORDER BY ticket_count DESC;

-- 4. Three-way JOIN: tickets with comments, showing who commented.
SELECT t.title, c.author, c.body
FROM tickets t
JOIN comments c ON c.ticket_id = t.id
ORDER BY t.title, c.created_at;

-- 5. JOIN with an aggregate: comment count per ticket (0 for tickets with none).
SELECT t.title, COUNT(c.id) AS comment_count
FROM tickets t
LEFT JOIN comments c ON c.ticket_id = t.id
GROUP BY t.id, t.title
ORDER BY comment_count DESC, t.title
LIMIT 5;

-- 6. UPDATE: reassign every open ticket from agent 2 to agent 3 (e.g. agent 2
--    went on leave). RETURNING shows exactly which rows changed.
UPDATE tickets
SET agent_id = 3
WHERE agent_id = 2 AND status = 'open'
RETURNING id, title, agent_id;

-- 7. UPDATE with a computed value: close a ticket and stamp closed_at in the
--    same statement (never trust the app server's clock for this — let the
--    database set it).
UPDATE tickets
SET status = 'closed', closed_at = now()
WHERE title = 'Mobile nav overlaps logo'
RETURNING title, status, closed_at;

-- 8. DELETE with a WHERE clause (always use one — a bare DELETE FROM wipes
--    the whole table). This also exercises the ON DELETE CASCADE on
--    comments.ticket_id: any comments on this ticket are removed with it.
DELETE FROM tickets
WHERE title = 'Broken link in docs'
RETURNING id, title;

-- 9. UPSERT with ON CONFLICT: inserting an agent that already exists (by
--    email) updates their name instead of erroring out.
INSERT INTO agents (name, email)
VALUES ('Chitra R. Iyer', 'chitra@example.com')
ON CONFLICT (email) DO UPDATE SET name = EXCLUDED.name
RETURNING id, name, email;

-- 10. Sequences + UUID keys side by side: agents.id uses a SERIAL (backed by
--     an implicit sequence), tickets.id uses a UUID default. This shows both
--     in the same query.
SELECT
    a.id          AS agent_serial_id,
    pg_get_serial_sequence('agents', 'id') AS backing_sequence,
    t.id          AS ticket_uuid_id
FROM agents a
JOIN tickets t ON t.agent_id = a.id
LIMIT 3;
