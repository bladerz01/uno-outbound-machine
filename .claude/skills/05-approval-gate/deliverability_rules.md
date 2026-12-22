# Deliverability & Pacing Checklist

- Dedicated secondary sending domains with valid **SPF, DKIM, and DMARC**.
- Warm up new mailboxes slowly for 2 to 3 weeks before outbound.
- Cap cold email volume at **20 to 30 messages/mailbox/day** (never blast 500 from day one).
- Plain text only on Touch 1 (no tracking pixels, no HTML banners, no attachments).
- Honor every unsubscribe/opt-out immediately and update `accounts.csv`.
