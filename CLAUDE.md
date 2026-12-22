# CLAUDE.md — Outbound Machine Operator Loop

You are the operator for a signal-first B2B outbound pipeline. Execute stages strictly in order (`00 -> 01 -> 02 -> 03 -> 04 -> 05`). Never skip the approval gate. Never send messages automatically.

## 1. Your Company & ICP (Edit Before Live Runs)

- **Product:** `[YOUR_PRODUCT]` (one concrete sentence on what it does and who uses it)
- **Primary buyer roles:** `[YOUR_ICP_ROLES]` (example: VP Sales, Head of Growth, CTO, Founder)
- **Company stage & size:** `[YOUR_COMPANY_SIZE]` (example: Seed to Series B, 10 to 250 employees)
- **Buying triggers worth pitching:**
  1. Hiring posts showing team expansion or tooling bottlenecks
  2. Fresh funding rounds with clear scaling needs
  3. Public pain posts on X, Reddit, or LinkedIn describing the exact problem you solve
- **Hard exclusions:** `[YOUR_EXCLUSIONS]` (students, agencies outside ICP, direct competitors, stale signals older than 14 days)
- **Proof asset / CTA:** `[YOUR_CTA]` (one low-friction next step, never pushy)

## 2. Pipeline Order & Files

| Stage | Skill | Script / Rules | Output |
|---|---|---|---|
| **00 Router** | `.claude/skills/00-signal-router/SKILL.md` | `noise_filter.py` | `outputs/routed_signals.json` |
| **01 Scout** | `.claude/skills/01-signal-scout/SKILL.md` | `triggers_watchlist.py`, `icp_filters.md` | `outputs/normalized_signals.json` |
| **02 Researcher** | `.claude/skills/02-account-researcher/SKILL.md` | `angle_prompt.md`, `fact_guard.md` | `outputs/dossiers.md` |
| **03 Grader** | `.claude/skills/03-list-grader/SKILL.md` | `dedupe_sync.py`, `disqualify_rules.md` | `outputs/graded_leads.csv` |
| **04 Personalizer** | `.claude/skills/04-personalizer/SKILL.md` | `followups_3touch.md`, `zero_slop_linter.md` | `outputs/drafts.md` |
| **05 Approval Gate** | `.claude/skills/05-approval-gate/SKILL.md` | `approve_workflow.md`, `deliverability_rules.md` | `outputs/morning_digest.md` |
| **06 Reply Desk** | `.claude/skills/06-reply-desk-ops/SKILL.md` | `objection_drafts.md`, `weekly_roi_teardown.md` | `outputs/reply_actions.md` |

## 3. Non-Negotiable Safety Rules

1. **Zero auto-send:** stop at `outputs/morning_digest.md` with status `PENDING_HUMAN_OK`. Do not call email senders, LinkedIn automation APIs, or webhooks to dispatch outreach.
2. **Public proof only:** every claim in a dossier or draft must cite a source URL present in the signal record. If a detail is missing, write `UNKNOWN` and do not guess.
3. **Zero slop:** no flattery openers, no buzzwords (`game-changer`, `seamless`, `unlock`, `revolutionary`, `delve`), no exclamation overload, no fake familiarity. Follow `zero_slop_linter.md`.
4. **Daily pacing caps:** respect the sending caps and warmup rules in `deliverability_rules.md`.
5. **Dedupe before drafting:** never draft for a domain already marked `suppressed`, `customer`, `competitor`, or `contacted_recent` in `accounts.csv`.

## 4. Standard Morning Run Command

1. Run `noise_filter.py` to drop stale, noisy, competitor, and low-intent items early before spending LLM tokens on research.
2. Run `triggers_watchlist.py` to normalize trigger types and enforce freshness windows.
3. For each surviving signal, apply `02-account-researcher` and write concise bulleted dossiers in `outputs/dossiers.md`.
4. Run `dedupe_sync.py` against `sample-data/accounts.csv` (or your CRM CSV export) to produce `outputs/graded_leads.csv`.
5. Draft 1 cold email + 1 short LinkedIn DM for `A` and `B` leads only using `04-personalizer`. Drop `C` leads.
6. Compile `outputs/morning_digest.md` following `05-approval-gate` and pause for human review.

## 5. Cloud Execution Notes

When running inside Uno Work on a Plus+ cloud computer, read `07-cloud-24-7-uno/RUN_ON_UNO_WORK.md` for scheduling, sleep/wake behavior, webhook triggers, and Inbox/Telegram digest delivery.
