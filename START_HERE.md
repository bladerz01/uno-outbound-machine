# Start Here — 10-Minute Setup

Pick the option that matches how you work today. Both options run the **exact same folder**.

## Option A — Local in Claude Code (Free, 10 Minutes)

1. Clone or unzip `uno-outbound-machine/` into a local folder.
2. Open `CLAUDE.md` and replace the bracketed ICP placeholders (`[YOUR_PRODUCT]`, `[YOUR_ICP_ROLES]`, `[YOUR_EXCLUSIONS]`).
3. Update `.claude/skills/01-signal-scout/icp_filters.md` and `.claude/skills/03-list-grader/disqualify_rules.md` with your real target industries, company sizes, and competitor domains.
4. Run the three deterministic scripts once on the sample dataset to confirm your Python 3 environment:
   ```bash
   python3 .claude/skills/00-signal-router/noise_filter.py --input sample-data/raw_signals.json --output outputs/routed_signals.json
   python3 .claude/skills/01-signal-scout/triggers_watchlist.py --input outputs/routed_signals.json --output outputs/normalized_signals.json
   python3 .claude/skills/03-list-grader/dedupe_sync.py --signals outputs/normalized_signals.json --accounts sample-data/accounts.csv --output outputs/graded_leads.csv
   ```
5. Open the folder in Claude Code and paste:
   ```text
   Read CLAUDE.md. Run the morning outbound loop on sample-data/ and save outputs/morning_digest.md. Do not send anything externally.
   ```
6. Swap `sample-data/raw_signals.json` for your real daily exports (job boards, funding alerts, Reddit/X/LinkedIn pain posts) when ready.

## Option B — Overnight in Uno Cloud (Laptop Closed)

Local loops stop the moment your laptop lid closes at 6 PM. To keep the signal router, research pass, and 7 AM approval digest running on schedule:

1. Read [`07-cloud-24-7-uno/RUN_ON_UNO_WORK.md`](07-cloud-24-7-uno/RUN_ON_UNO_WORK.md).
2. Drop this repository onto an **Uno Work Plus** cloud computer (`$20/month`, or `$30/month` in the Americas on a server in the Netherlands with a clean US exit IP, `+ VAT`).
3. Turn on keep-awake mode (`"runs": "always"`) or wake the box with an incoming HTTP webhook before your morning scan.
4. Route the `05-approval-gate` morning digest to **Uno Inbox** or **Telegram** so you review and approve in 2 minutes over coffee.

Get started at [uno.place](https://uno.place/?utm_source=github&utm_medium=lead_magnet&utm_campaign=outbound_machine).
