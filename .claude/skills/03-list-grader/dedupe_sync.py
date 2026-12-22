#!/usr/bin/env python3
"""Step 3 List & Lead Grader: dedupe against accounts CSV, grade A/B/C, output sorted CSV."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

SUPPRESSED_STATUSES = {"customer", "competitor", "contacted_recent", "suppressed", "do_not_contact"}
DECISION_ROLES = ("founder", "co-founder", "ceo", "cto", "vp", "head", "director", "revops")


def load_accounts(path: Path) -> dict[str, dict[str, str]]:
    mapping: dict[str, dict[str, str]] = {}
    if not path.exists():
        return mapping
    with path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            domain = str(row.get("domain", "")).strip().lower()
            if domain:
                mapping[domain] = row
    return mapping


def main() -> int:
    parser = argparse.ArgumentParser(description="Deduplicate signals and grade leads A/B/C.")
    parser.add_argument("--signals", required=True, help="Path to outputs/normalized_signals.json")
    parser.add_argument("--accounts", required=True, help="Path to accounts CSV (CRM export)")
    parser.add_argument("--output", required=True, help="Path to outputs/graded_leads.csv")
    args = parser.parse_args()

    payload = json.loads(Path(args.signals).read_text(encoding="utf-8"))
    accounts = load_accounts(Path(args.accounts))

    seen_domains: set[str] = set()
    rows = []

    for sig in payload.get("signals", []):
        domain = str(sig.get("domain", "")).strip().lower()
        if not domain or domain in seen_domains:
            continue
        seen_domains.add(domain)

        existing = accounts.get(domain, {})
        existing_status = str(existing.get("status", "new")).strip().lower()
        role = str(sig.get("contact_role", "")).strip().lower()
        score = int(sig.get("intent_score") or 0)
        is_decision_maker = any(token in role for token in DECISION_ROLES)

        if existing_status in SUPPRESSED_STATUSES:
            grade = "SUPPRESSED"
            action = f"skip ({existing_status})"
        elif score >= 42 and is_decision_maker:
            grade = "A"
            action = "draft_email_and_dm"
        elif score >= 30:
            grade = "B"
            action = "draft_single_touch"
        else:
            grade = "C"
            action = "hold"

        rows.append(
            {
                "grade": grade,
                "intent_score": score,
                "company": sig["company"],
                "domain": domain,
                "contact_name": sig["contact_name"],
                "contact_role": sig["contact_role"],
                "trigger_type": sig["trigger_type"],
                "posted_at": sig["posted_at"],
                "crm_status": existing_status,
                "next_action": action,
                "source_url": sig["url"],
            }
        )

    rank = {"A": 0, "B": 1, "C": 2, "SUPPRESSED": 3}
    rows.sort(key=lambda r: (rank.get(r["grade"], 9), -int(r["intent_score"]), r["company"]))

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "grade",
        "intent_score",
        "company",
        "domain",
        "contact_name",
        "contact_role",
        "trigger_type",
        "posted_at",
        "crm_status",
        "next_action",
        "source_url",
    ]
    with out_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    counts = {g: sum(1 for r in rows if r["grade"] == g) for g in ("A", "B", "C", "SUPPRESSED")}
    print(f"[03-list-grader] total={len(rows)} grades={counts} -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
