# Stripe-style mock 02 — Webhook Delivery Engine

Original practice exercise, no official Stripe affiliation. Python 3.9+.
Open the folder in VS Code. Select Python, then run:
```sh
python setup.py
python run_tests.py 1
```
On macOS/Linux use python3 if needed. Edit only solution.py. The interviewer
announces which prompt to open. Do not read later questions early.

| Part | Prompt | Visible + hashed |
|---|---|---:|
| 1 | [Routing](questions/part1.md) | 3 + 30 |
| 2 | [Subscription rules](questions/part2.md) | 3 + 30 |
| 3 | [Retry planner](questions/part3.md) | 3 + 30 |
| 4 | [Dispatch capacity](questions/part4.md) | 3 + 30 |

Run python run_tests.py 2, 3, or 4 as each part is released. Tests include
earlier parts by default. Use --only for just the chosen part, --visible-only
for examples. VS Code tasks are included. All runs use a five-second
per-case timeout by default. No external dependencies.

The tests folder contains generated inputs and salted SHA-256 expected-output
hashes, not the reference solution. This conceals plaintext expected outputs;
inputs remain inspectable, and local hashing is not secure proctoring.
The interviewer has a separate private test suite. No AI during the timed mock.
