# Sender guard

Sits between a contact list and the WhatsApp Cloud API and prevents duplicate messages.

Each contact is marked as reserved before the API is called. If the program stops or the API does not respond, the next run skips that contact. Unclear sends are held for a person to check and are not retried automatically.

## Before a live run

- Campaigns run in dry-run mode by default and list who will be messaged and who is excluded.
- A live run requires the name of the person who approved it.
- Sending stops if the number's quality rating is not green.
- Contacts without consent, contacts who opted out and contacts messaged in the last seven days are skipped.

## After sending

- Delivery receipts can arrive late, twice or out of order, so a status only moves forward.
- "Stop" is treated as a permanent opt-out and "not now" as a pause.

`fake-api.js` is a mock of the real API and includes timeouts where the message was still delivered.

## Tests

The same campaign is run four times with 40% of requests timing out, and each number receives at most one message.
