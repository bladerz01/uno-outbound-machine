# Skill 02 — Account Researcher

## Purpose
Build a crisp 60-second dossier for each normalized signal using public proof only, so personalization anchors to a real event rather than vague praise.

## Steps
1. Read `outputs/normalized_signals.json`.
2. For each account, fill the template below inside `outputs/dossiers.md`.
3. Enforce every constraint in `fact_guard.md` before handing off to `03-list-grader`.

## Dossier Template
```markdown
### [Company] ([domain]) — [contact_name], [contact_role]
- **Trigger:** [exact title + posted_at date]
- **Source URL:** [exact URL from signal record]
- **Observed pain / shift:** [1 concrete sentence grounded in source summary]
- **Angle:** [use angle_prompt.md to map trigger -> concrete problem]
- **Unknowns:** [explicitly list anything not confirmed, e.g., current email tool]
```
