-- Seed data for practice queries. Small on purpose (a handful of agents,
-- ~20 tickets) so query results are easy to eyeball and verify by hand.

INSERT INTO agents (name, email) VALUES
    ('Asha Rao',    'asha@example.com'),
    ('Ben Okafor',  'ben@example.com'),
    ('Chitra Iyer', 'chitra@example.com');

-- Tickets spread across priorities/statuses, with one left unassigned
-- (agent_id NULL) on purpose, to practice LEFT JOIN later.
INSERT INTO tickets (title, priority, status, agent_id, created_at, closed_at) VALUES
    ('Login page throws 500',        'high',   'closed',      1, now() - interval '20 days', now() - interval '18 days'),
    ('Typo in footer',                'low',    'closed',      2, now() - interval '19 days', now() - interval '19 days'),
    ('Checkout fails for INR cards',  'high',   'in_progress', 1, now() - interval '15 days', NULL),
    ('Slow dashboard load',           'medium', 'open',        3, now() - interval '14 days', NULL),
    ('Dark mode contrast bug',        'low',    'open',        2, now() - interval '13 days', NULL),
    ('Export CSV missing a column',   'medium', 'closed',      3, now() - interval '12 days', now() - interval '10 days'),
    ('API returns stale cache',       'high',   'in_progress', 1, now() - interval '11 days', NULL),
    ('Mobile nav overlaps logo',      'low',    'open',       NULL, now() - interval '10 days', NULL),
    ('Password reset email delayed',  'medium', 'open',        2, now() - interval '9 days',  NULL),
    ('Duplicate webhook events',      'high',   'open',        1, now() - interval '8 days',  NULL),
    ('Search ignores filters',        'medium', 'closed',      3, now() - interval '7 days',  now() - interval '6 days'),
    ('Onboarding tour skips step 2',  'low',    'open',        2, now() - interval '6 days',  NULL),
    ('Report totals off by one',      'high',   'in_progress', 1, now() - interval '5 days',  NULL),
    ('Timezone shown wrong in UI',    'medium', 'open',        3, now() - interval '4 days',  NULL),
    ('Broken link in docs',           'low',    'closed',      2, now() - interval '3 days',  now() - interval '2 days'),
    ('Rate limit too aggressive',     'high',   'open',       NULL, now() - interval '3 days', NULL),
    ('Avatar upload fails > 2MB',     'medium', 'open',        1, now() - interval '2 days',  NULL),
    ('Settings page blank on Safari', 'high',   'open',        3, now() - interval '2 days',  NULL),
    ('Notification badge stuck',      'low',    'open',        2, now() - interval '1 days',  NULL),
    ('Invoice PDF missing tax line',  'high',   'open',        1, now() - interval '1 days',  NULL);

INSERT INTO comments (ticket_id, author, body) VALUES
    ((SELECT id FROM tickets WHERE title = 'Login page throws 500'),       'Asha Rao',  'Reproduced on staging, root-caused to a null session token.'),
    ((SELECT id FROM tickets WHERE title = 'Login page throws 500'),       'Asha Rao',  'Fixed in deploy 482, verified on prod.'),
    ((SELECT id FROM tickets WHERE title = 'Checkout fails for INR cards'),'Asha Rao',  'Gateway returns a currency-mismatch error; investigating.'),
    ((SELECT id FROM tickets WHERE title = 'Slow dashboard load'),        'Chitra Iyer','Looks like an N+1 query on the widgets endpoint.'),
    ((SELECT id FROM tickets WHERE title = 'API returns stale cache'),    'Asha Rao',  'Cache TTL was set to 24h instead of 5m, correcting.'),
    ((SELECT id FROM tickets WHERE title = 'Duplicate webhook events'),   'Asha Rao',  'Customer confirms retries are from their side, not ours.'),
    ((SELECT id FROM tickets WHERE title = 'Report totals off by one'),   'Asha Rao',  'Off-by-one is in the pagination boundary, not the sum itself.');
