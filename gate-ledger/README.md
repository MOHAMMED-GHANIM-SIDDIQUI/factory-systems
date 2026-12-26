# Gate ledger

Attendance tracking for an unreliable network, in two small files.

- `outbox.js` runs on the guard's phone. Each tap is stored with a request ID, and stays in the outbox until the ledger confirms it.
- `ledger.js` is an append-only record. If the same request ID arrives again, it returns the original receipt and does not add a new entry.

## Rules

- Corrections are added as new entries with a name and a reason. The original entry is kept.
- A missing exit is shown as "inside" and is not counted as zero hours.
- Two entries in a row for the same person are flagged for review.
- Guards can record entries. HR can also correct them and read reports.

## Tests

200 taps are sent through a network that loses 30% of requests and 30% of responses, and the ledger ends with exactly 200 entries.

This version keeps data in memory. Production use would also need storage, sign-in and a server.
