# Disqualify & Dedupe Rules

Automatically skip any domain that matches:
- Existing customer (`customer`)
- Direct competitor (`competitor`)
- Touched in the last 30 days (`contacted_recent`)
- Explicit opt-out (`suppressed` / `do_not_contact`)
- Duplicate row in the same morning batch (keep only the highest-intent signal per domain)
- Non-decision-maker role with no clear budget or operational ownership
