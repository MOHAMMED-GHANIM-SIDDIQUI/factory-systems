# Sender guard

Sits between a contact list and the WhatsApp Cloud API, and makes sure nobody is messaged twice.

**The rule that matters.** Write "reserved" before calling the API. If the program stops halfway, or the API never answers, the person is already on record and the next run skips them. An unclear send is parked for a human. The code never decides to try again.

**Before a live run**

- A dry run is the default. It lists who would be messaged and why everyone else was left out.
- A live run needs the name of the person who approved it.
- It stops if the number's quality rating is not green.
- People without consent, people who opted out, and people messaged in the last seven days are skipped.

**After sending**

- Receipts can arrive late, twice or out of order. A status only moves forward.
- "Stop" is final. "Not now" is a pause.

`fake-api.js` stands in for the real API, including timeouts where the message was delivered anyway.

**Tests.** The same campaign runs four times with 40% timeouts. No number is ever messaged twice.
