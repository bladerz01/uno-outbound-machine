# Skill 01 — Signal Scout

## Purpose
Normalize every buying signal that survived `00-signal-router`, score trigger freshness, and group signals by buying-intent category (`hiring`, `funding`, `pain_post`, `stack_switch`).

## Command
```bash
python3 .claude/skills/01-signal-scout/triggers_watchlist.py \
  --input outputs/routed_signals.json \
  --output outputs/normalized_signals.json \
  --reference-date 2026-12-22
```

## Rules
- Keep only signals matching `.claude/skills/01-signal-scout/icp_filters.md`.
- Always preserve the original `url` and `posted_at` date for citation downstream.
- Never invent a trigger that is not present in the source summary.
