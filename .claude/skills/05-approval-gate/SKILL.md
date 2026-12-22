# Skill 05 — Human Approval Gate

## Purpose
Package the morning batch into one readable digest for **Uno Inbox** or **Telegram**. Enforce zero auto-sending.

## Rules
1. Mark every item `PENDING_HUMAN_OK`.
2. Show the lead grade (`A`/`B`), source link, exact trigger, and proposed draft side by side.
3. Follow `approve_workflow.md` for `Approve / Edit / Skip`.
4. Respect pacing and warmup limits in `deliverability_rules.md` before queuing anything into an external sender.
