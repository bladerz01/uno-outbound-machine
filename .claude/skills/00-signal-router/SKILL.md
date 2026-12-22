# Skill 00 — Signal Router (`Step 0 · Filter`)

## Purpose
Act as the cheap deterministic gate **before** LLM research agents wake up. Drop stale, promo, giveaway, competitor, and wrong-size signals early so downstream agents only touch real buying intent.

## Inputs
- `raw_signals.json` (array of signal objects with `id`, `source`, `company`, `domain`, `contact_name`, `contact_role`, `title`, `summary`, `url`, `posted_at`, `employees`, `tags`)

## Command
```bash
python3 .claude/skills/00-signal-router/noise_filter.py \
  --input sample-data/raw_signals.json \
  --output outputs/routed_signals.json \
  --reference-date 2026-12-22
```

## Decision Rules
1. Drop if `posted_at` is older than `--max-age-days` (default: `14`).
2. Drop if `employees` is outside `--min-employees` (`5`) to `--max-employees` (`500`).
3. Drop if `domain` matches `--competitors` (comma-separated) or contains a blocked role (`student`, `intern`, `hr bot`).
4. Drop if `title` or `summary` hits noise/promo phrases (`giveaway`, `comment yes`, `burner domain`, `store associate`, `logo gig`, `homework`).
5. Drop if `url` is missing or empty (no public proof means zero downstream research).

## Output
Writes `outputs/routed_signals.json` containing:
- `summary`: `{ total_in, kept, dropped, drop_rate_pct, drop_reasons }`
- `signals`: surviving high-signal records passed to `01-signal-scout`
