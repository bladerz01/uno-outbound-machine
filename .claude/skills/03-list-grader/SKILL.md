# Skill 03 — List & Lead Grader

## Purpose
Deduplicate accounts against existing CRM/CSV records (`customer`, `competitor`, `contacted_recent`, `suppressed`), compute an `A / B / C` fit grade, and drop bad fits before drafting copy.

## Command
```bash
python3 .claude/skills/03-list-grader/dedupe_sync.py \
  --signals outputs/normalized_signals.json \
  --accounts sample-data/accounts.csv \
  --output outputs/graded_leads.csv
```

## Grading Rules
- **A (draft email + LinkedIn DM):** intent score `>= 42` AND buyer role matches ICP.
- **B (draft 1 concise touch):** intent score `30..41` AND eligible status.
- **C (hold / skip):** below `30`, missing contact role, or ambiguous fit.
- **SUPPRESSED (never draft):** domain exists in `accounts.csv` as `customer`, `competitor`, `contacted_recent`, or `suppressed`.
