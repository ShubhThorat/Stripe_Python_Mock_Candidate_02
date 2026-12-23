# Part 1 — Route webhooks (8 min)

A platform notifies merchant integrations when events occur. Implement
`part1(events, endpoints)` to create delivery jobs.

Each event is a dict with keys:
- id: string; merchant: string; topic: nonempty dot-separated string; time: nonnegative integer (seconds).

Each endpoint is a dict with keys:
- id: string (unique across endpoints); merchant: string; topics: list of strings.
- Additional configuration keys may exist; ignore them for this part.

Create a job if the event merchant equals the endpoint merchant and the event
topic is exactly one of its subscribed topics. A topic listed more than once
does not create extra jobs. Each matched event/endpoint pair produces a tuple
(event_id, endpoint_id, due_time) where due_time is the event time.
Return a list of tuples sorted by (due_time, event_id, endpoint_id).
For Part 1 all event IDs are unique. Inputs may be empty; strings are case
sensitive; events and endpoints may be out of order. No mutation of inputs.

Example:
```python
events = [
    {"id":"e2","merchant":"m1","topic":"invoice.paid","time":12},
    {"id":"e1","merchant":"m1","topic":"payment.failed","time":10}
]
endpoints = [
    {"id":"w1","merchant":"m1","topics":["invoice.paid"]},
    {"id":"w2","merchant":"m2","topics":["invoice.paid"]}
]
```
Expected: `[("e2","w1",12)]`

Run `python run_tests.py 1`.
