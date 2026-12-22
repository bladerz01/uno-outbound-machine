#!/usr/bin/env python3
"""Step 1 Signal Scout: validate freshness, normalize trigger type, and weight signals."""

from __future__ import annotations

import argparse
import json
from datetime import date, datetime
from pathlib import Path

SOURCE_WEIGHTS = {
    "pain_post": 35,
    "stack_switch": 32,
    "funding": 25,
    "hiring": 22,
}


def parse_date(raw: str) -> date:
    return datetime.strptime(str(raw).strip()[:10], "%Y-%m-%d").date()


def main() -> int:
    parser = argparse.ArgumentParser(description="Normalize and score routed buying signals.")
    parser.add_argument("--input", required=True, help="Path to outputs/routed_signals.json")
    parser.add_argument("--output", required=True, help="Path to outputs/normalized_signals.json")
    parser.add_argument("--reference-date", default="", help="YYYY-MM-DD (defaults to input ref date or today)")
    args = parser.parse_args()

    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    raw_ref = args.reference_date or payload.get("reference_date") or date.today().isoformat()
    ref_date = parse_date(raw_ref)

    normalized = []
    for item in payload.get("signals", []):
        posted = parse_date(item["posted_at"])
        age_days = max(0, (ref_date - posted).days)
        source = str(item.get("source", "unknown")).strip().lower()
        tags = {str(t).lower() for t in item.get("tags", [])}

        if "stack-switch" in tags:
            trigger_type = "stack_switch"
        else:
            trigger_type = source

        base_weight = SOURCE_WEIGHTS.get(trigger_type, 15)
        freshness_bonus = max(0, 14 - age_days)
        intent_score = base_weight + freshness_bonus

        normalized.append(
            {
                "id": item["id"],
                "company": item["company"],
                "domain": item["domain"].strip().lower(),
                "contact_name": item["contact_name"],
                "contact_role": item["contact_role"],
                "trigger_type": trigger_type,
                "title": item["title"],
                "summary": item["summary"],
                "url": item["url"],
                "posted_at": posted.isoformat(),
                "age_days": age_days,
                "employees": int(item.get("employees") or 0),
                "region": item.get("region", "UNKNOWN"),
                "intent_score": intent_score,
                "tags": sorted(tags),
            }
        )

    normalized.sort(key=lambda x: (-x["intent_score"], x["age_days"], x["company"]))

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(
            {
                "reference_date": ref_date.isoformat(),
                "count": len(normalized),
                "signals": normalized,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"[01-signal-scout] normalized={len(normalized)} top={normalized[0]['company']} ({normalized[0]['intent_score']})" if normalized else "[01-signal-scout] normalized=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
