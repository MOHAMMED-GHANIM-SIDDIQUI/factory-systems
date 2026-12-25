# Gate ledger

Attendance that survives a bad network, in two small files.

- `outbox.js` runs on the guard's phone. A tap is stored with a request ID and the screen moves on. Entries stay in the outbox until the ledger confirms them.
- `ledger.js` is the record. Nothing is edited or deleted. If a request ID arrives again, it returns the first receipt and saves nothing.

**Why both halves matter.** When a request gets no answer, the phone cannot know if it was saved. Sending again might count someone twice. Not sending might lose them. With a request ID made at the tap, sending again is always safe.

**Other choices**

- Corrections are new entries with a name and a reason. The original stays.
- A missing exit shows as "inside". It never becomes zero hours.
- Two entries in a row are flagged for a person to check.
- Guards can record but not read reports or correct. HR can do all three.

**Tests.** 200 taps go through a network that loses 30% of requests and 30% of answers. Exactly 200 entries come out.

**Not included.** This version keeps everything in memory. A real one needs storage, sign-in and a server.
