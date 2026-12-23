# Part 3 — Retry planner (12 min)

Implement `part3(events, endpoints, attempts, now)`.

Start with Part 2 routing (deduplication happens across all events before
filtering). Keep only jobs whose event time is <= now. For each job, decide
whether it is still pending and its next eligible delivery time.

Each attempt is a dict:
- id: string; event: event ID; endpoint: endpoint ID;
- time: nonnegative integer; result: "ok", "permanent", or "retry".

Ignore attempts after now BEFORE deduplicating attempt IDs. Among remaining
attempts, first occurrence of each ID in input order wins, even if invalid.
Then process the retained attempts in increasing (time, id) order.

Each job begins with due = event time and zero accepted attempts.
Ignore attempts that refer to unknown jobs, closed jobs, or have time < due.
An accepted attempt increments the attempt count:
- ok or permanent: close the job forever.
- retry: if the count reaches 4, close it forever; otherwise new due =
  attempt time + 2**count (delays of 2, 4, 8 seconds).

Return every still-pending job as (event_id, endpoint_id, due_time), including
jobs whose next due time is after now. Sort by (due_time,event_id,endpoint_id).
No attempts are synthesized. No input mutation.

Example: e1 routes to w1 at time 10. A retry at 10 sets due=12; a retry
at 11 is ignored; a retry at 12 sets due=16. At now=12 return:
`[("e1","w1",16)]`.

Run `python run_tests.py 3`.
