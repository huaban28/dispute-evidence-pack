#!/usr/bin/env python3
"""Completeness checker for a dispute evidence index (stdlib only).

Usage:
  python3 src/check_pack.py sample/evidence-index.csv \
      --reason product_not_received --deadline 2026-12-31

Exits 0 when every required exhibit type for the reason is present,
1 when something is missing. Synthetic/local only: reads a CSV you made.
"""
import argparse
import csv
import datetime
import sys

REQUIRED = {
    "fraudulent": {"order_record", "usage_proof", "communications"},
    "product_not_received": {"order_record", "delivery_proof", "communications"},
    "duplicate": {"order_record", "delivery_proof", "communications"},
    "subscription_canceled": {"order_record", "communications", "usage_proof"},
    "credit_not_processed": {"order_record", "refund_record", "communications"},
}


def check(index_path, reason, deadline=None, today=None):
    with open(index_path, newline="", encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh) if (r.get("type") or "").strip()]
    present = {(r["type"]).strip() for r in rows}
    required = REQUIRED[reason]
    missing = sorted(required - present)
    result = {
        "reason": reason,
        "exhibits": len(rows),
        "present": sorted(present),
        "missing": missing,
        "complete": not missing,
    }
    if deadline:
        due = datetime.date.fromisoformat(deadline)
        now = today or datetime.date.today()
        result["days_left"] = (due - now).days
    return result


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("index", help="evidence-index.csv")
    ap.add_argument("--reason", required=True, choices=sorted(REQUIRED))
    ap.add_argument("--deadline", help="evidence due date, YYYY-MM-DD")
    args = ap.parse_args(argv)
    r = check(args.index, args.reason, args.deadline)
    print(f"reason={r['reason']} exhibits={r['exhibits']} "
          f"present={','.join(r['present'])}")
    if "days_left" in r:
        print(f"days_left={r['days_left']}")
    if r["complete"]:
        print("COMPLETE: all required exhibit types present")
        return 0
    print(f"MISSING: {', '.join(r['missing'])}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
