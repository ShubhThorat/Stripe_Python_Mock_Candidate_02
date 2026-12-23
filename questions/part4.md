# Part 4 — Capacity-limited dispatch (15 min)

Implement `part4(events, endpoints, attempts, now, horizon)` to forecast the
next attempt of each pending job from Part 3.

Each endpoint may contain capacity, a nonnegative integer (default 1).
It is the maximum jobs that endpoint can dispatch per integer second.
Capacity 0 means nothing can be scheduled. Capacity is independent per endpoint.
Historical attempts do not consume forecast capacity.

Process pending jobs by (due_time,event_id,endpoint_id). For each, find the
earliest integer second >= max(now,due_time) with capacity remaining for its
endpoint. If that second exceeds horizon, omit the job. Otherwise reserve a
slot and emit (event_id,endpoint_id,scheduled_time,attempt_number) where
attempt_number is one plus the accepted attempts counted in Part 3.
Only one forecast dispatch per pending job: no simulated failures or extra retries.

Return a list of tuples sorted by (scheduled_time,event_id,endpoint_id).
now and horizon are nonnegative; horizon < now returns []. They can be large
(up to 10**12), so avoid iterating across empty seconds.
No input mutation.

Example: three jobs e1,e2,e3 are due at 10 for w1 with capacity 2, no history,
now=10, horizon=11.
Expected: `[("e1","w1",10,1),("e2","w1",10,1),("e3","w1",11,1)]`.
If horizon=10, omit e3.

Run `python run_tests.py 4`.
