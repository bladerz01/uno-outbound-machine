#!/usr/bin/env python3
"""Step 0 Signal Router: deterministic stdlib noise filter before agents wake."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import date, datetime
from pathlib import Path

NOISE_PHRASES = (
    "giveaway",
    "comment yes",
    "homework",
    "store associate",
    "burner domain",
    "50,000 cold emails",
    "logo gig",
    "weekend gig",
)

BLOCKED_ROLES = ("student", "intern", "hr bot")


def parse_iso_date(raw: str) -> date | None:
    try:
        return datetime.strptime(str(raw).strip()[:10], "%Y-%m-%d").date()
    except Exception:
        return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Filter noisy buying signals before agent research.")
    parser.add_argument("--input", required=True, help="Path to raw signals JSON array.")
    parser.add_argument("--output", required=True, help="Path to routed signals JSON output.")
    parser.add_argument("--max-age-days", type=int, default=14)
    parser.add_argument("--min-employees", type=int, default=5)
    parser.add_argument("--max-employees", type=int, default=500)
    parser.add_argument("--competitors", default="rivalsandbox.example")
    parser.add_argument("--reference-date", default="", help="YYYY-MM-DD (defaults to today).")
    args = parser.parse_args()

    ref_date = parse_iso_date(args.reference_date) if args.reference_date else date.today()
    if ref_date is None:
        raise SystemExit(f"Invalid --reference-date: {args.reference_date}")

    competitors = {d.strip().lower() for d in args.competitors.split(",") if d.strip()}
    raw_items = json.loads(Path(args.input).read_text(encoding="utf-8"))

    kept = []
    reasons: Counter[str] = Counter()

    for item in raw_items:
        url = str(item.get("url", "")).strip()
        domain = str(item.get("domain", "")).strip().lower()
        role = str(item.get("contact_role", "")).strip().lower()
        blob = f"{item.get('title', '')} {item.get('summary', '')}".lower()
        posted = parse_iso_date(item.get("posted_at", ""))
        employees = int(item.get("employees") or 0)
        tags = {str(t).lower() for t in item.get("tags", [])}

        if not url:
            reasons["missing_proof_url"] += 1
        elif domain in competitors or "competitor" in tags:
            reasons["competitor_domain"] += 1
        elif posted is None or (ref_date - posted).days > args.max_age_days:
            reasons["stale_signal"] += 1
        elif any(br in role for br in BLOCKED_ROLES):
            reasons["non_buyer_role"] += 1
        elif employees < args.min_employees or employees > args.max_employees:
            reasons["company_size_out_of_icp"] += 1
        elif any(phrase in blob for phrase in NOISE_PHRASES) or "giveaway" in tags or "noise" in tags:
            reasons["noise_or_promo"] += 1
        else:
            kept.append(item)

    total = len(raw_items)
    dropped = total - len(kept)
    drop_rate = round((dropped / total * 100.0), 1) if total else 0.0

    payload = {
        "reference_date": ref_date.isoformat(),
        "summary": {
            "total_in": total,
            "kept": len(kept),
            "dropped": dropped,
            "drop_rate_pct": drop_rate,
            "drop_reasons": dict(reasons),
        },
        "signals": kept,
    }

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print(
        f"[00-signal-router] in={total} kept={len(kept)} dropped={dropped} "
        f"({drop_rate}% noise dropped) reasons={dict(reasons)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
