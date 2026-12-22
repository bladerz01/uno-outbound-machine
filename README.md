# Uno Outbound Machine (1 Router + 6 Claude Code Agents)

A signal-first B2B outbound system built for **Claude Code** with a hard **Human Approval Gate**.

Instead of blasting generic sequences or letting your outbound loop die the moment you close your laptop, this kit separates noise filtering, signal discovery, public-proof research, grading, copywriting, approval, and reply handling into focused skills driven by one `CLAUDE.md` operator file.

```text
  Hiring Posts  ─┐
  Funding News  ─┼──► [ 0/ Signal Router ]  (drops ~68% noise early)
  Pain Posts    ─┘            │
                              ▼
                     [ 01 Signal Scout ]        normalizes fresh buying signals
                              │
                              ▼
                     [ 02 Account Researcher ]  builds 60s public-proof dossier
                              │
                              ▼
                     [ 03 List & Lead Grader ]  dedupes + grades A / B / C fit
                              │
                              ▼
                     [ 04 Personalizer ]        drafts zero-slop email + LinkedIn DM
                              │
                              ▼
                     [ 05 Approval Gate ]       queues 7 AM digest (0 auto-sent)
                              │
                              ▼
                     [ HUMAN OK ✓ ] ──► [ 06 Reply Desk & Ops ]
```

## Two Ways to Run

- **Option A — Local in Claude Code (free, 10 minutes):** clone this folder, edit your ICP in `CLAUDE.md`, test the three stdlib Python scripts against `sample-data/`, and run the morning loop on demand.
- **Option B — Always-On in Uno Cloud:** move the exact same folder onto an Uno Work cloud computer (Plus plan and up) so scheduled signal scans and the 7 AM approval digest keep running overnight after you close your laptop. See [`07-cloud-24-7-uno/RUN_ON_UNO_WORK.md`](07-cloud-24-7-uno/RUN_ON_UNO_WORK.md).

## Quickstart (Local, Zero External Dependencies)

```bash
git clone https://github.com/bladerz01/uno-outbound-machine.git
cd uno-outbound-machine

# 1. Step 0 Router: filter noise, stale posts, and non-ICP items
python3 .claude/skills/00-signal-router/noise_filter.py \
  --input sample-data/raw_signals.json \
  --output outputs/routed_signals.json

# 2. Step 1 Scout: validate freshness and normalize buying signals
python3 .claude/skills/01-signal-scout/triggers_watchlist.py \
  --input outputs/routed_signals.json \
  --output outputs/normalized_signals.json

# 3. Step 3 Grader: deduplicate accounts, grade A/B/C fit, sort CSV
python3 .claude/skills/03-list-grader/dedupe_sync.py \
  --signals outputs/normalized_signals.json \
  --accounts sample-data/accounts.csv \
  --output outputs/graded_leads.csv
```

Then open the folder in Claude Code and run:

```text
Read CLAUDE.md and run the full morning outbound loop on sample-data/. Stop at 05-approval-gate and write the morning digest without sending anything.
```

## Repository Structure

```text
uno-outbound-machine/
├── README.md
├── START_HERE.md
├── CLAUDE.md
├── LICENSE
├── sample-data/
│   ├── raw_signals.json
│   └── accounts.csv
├── .claude/skills/
│   ├── 00-signal-router/      # SKILL.md + noise_filter.py
│   ├── 01-signal-scout/       # SKILL.md + triggers_watchlist.py + icp_filters.md
│   ├── 02-account-researcher/ # SKILL.md + angle_prompt.md + fact_guard.md
│   ├── 03-list-grader/        # SKILL.md + dedupe_sync.py + disqualify_rules.md
│   ├── 04-personalizer/       # SKILL.md + followups_3touch.md + zero_slop_linter.md
│   ├── 05-approval-gate/      # SKILL.md + approve_workflow.md + deliverability_rules.md
│   └── 06-reply-desk-ops/     # SKILL.md + objection_drafts.md + weekly_roi_teardown.md
└── 07-cloud-24-7-uno/
    └── RUN_ON_UNO_WORK.md
```

## Safety & Scope

- **Zero auto-sending:** `05-approval-gate` writes markdown digests and CSV queues. Nothing sends an email or LinkedIn DM without an explicit human OK.
- **Public proof only:** `02-account-researcher/fact_guard.md` forbids invented claims, guessed revenue, or fake compliments.
- **No external API keys required to test:** all included Python scripts use the Python 3 standard library only. Bring your own signal feeds, enrichment sources, and email sender when going live.
- **Drop-rate note:** the ~68% noise drop depends on your raw signal sources and the exclusion rules in `00-signal-router/noise_filter.py`. On the bundled sample dataset, 6 of 10 noisy items are dropped (60%) so you can inspect every reason code.

## Running Overnight in Uno Cloud

Cloud computers on Uno start from $5/month ($10 in the Americas on a server in the Netherlands with a clean US exit IP), + VAT. **Uno Work in the cloud** (always-on keep-awake mode, scheduled automations, Uno Inbox / Telegram delivery, and Cloud Handoff) starts on **Plus** ($20/month, or $30/month in the Americas, + VAT).

Learn more at [uno.place](https://uno.place/?utm_source=github&utm_medium=lead_magnet&utm_campaign=outbound_machine).

## License

MIT — see [`LICENSE`](LICENSE).
