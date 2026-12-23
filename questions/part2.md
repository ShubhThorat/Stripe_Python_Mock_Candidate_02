# Part 2 — Subscription rules and duplicate events (10 min)

Implement `part2(events, endpoints)`, preserving the Part 1 output and sort
order. Extend routing as follows:

- Event IDs may repeat. Only the first occurrence in the input list counts
  (even if it does not match any endpoint). Deduplicate before sorting.
- Endpoint enabled defaults to True; disabled endpoints get no jobs.
- merchant must still match exactly.
- topics now supports exact patterns, "*" (any topic), and suffix ".*":
  "invoice.*" matches "invoice.paid" and "invoice.paid.late", but NOT "invoice"
  or "invoices.paid". Internally it is a prefix match including the dot, with
  at least one character after that dot. No other wildcard syntax is valid.
- Optional endpoint exclude list (default []) contains the same pattern
  types. A match in exclude blocks delivery even if topics matches.
- If multiple include patterns match, still only one job per pair.
- Topics and patterns are case sensitive. No input mutation.

Example: e1 at time 10 has topic invoice.paid; e2 at time 11 has topic
invoice.failed. Both are for m1. w1 belongs to m1, topics ["invoice.*"],
exclude ["invoice.failed"].
Expected: `[("e1","w1",10)]`.
An endpoint with topics ["*"] and enabled False receives nothing.

Run `python run_tests.py 2`.
