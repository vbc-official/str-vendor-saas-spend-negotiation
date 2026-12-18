#!/usr/bin/env python3
"""Python runner and input validator for str-vendor-saas-spend-negotiation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "391",
  "slug": "str-vendor-saas-spend-negotiation",
  "title": "Auditing Software Subscriptions and Negotiating Vendor Renewals",
  "description": "Systematically audits SaaS, cloud, and vendor spend to eliminate zombie seats, consolidate overlapping tools, and negotiate 15-35% renewal discounts before auto-renewal deadlines.",
  "category": "Startup, SaaS & Business Finance",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Credit Card & AP Ledger",
      "detail": "Trailing 12 months of all software, cloud, and recurring vendor charges."
    },
    {
      "field": "Contract & Renewal Dates",
      "detail": "MSA/Order Form end dates, auto-renewal notice periods (30/60/90 days), and uplift caps."
    },
    {
      "field": "Seat Utilization Logs",
      "detail": "SSO/Okta or admin console last-login data showing active vs dormant seats."
    },
    {
      "field": "Alternative Quotes",
      "detail": "Benchmark pricing or competing vendor quotes for top 10 spend items."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Build Complete Vendor Spend Inventory",
      "actions": [
        "Export all corporate card, ACH, and invoice payments to catch shadow SaaS outside the main AP ledger.",
        "Rank vendors by annualized spend and flag the top 20% driving 80% of total cost."
      ]
    },
    {
      "stepTitle": "Audit Seat Utilization and Redundancy",
      "actions": [
        "Pull 90-day login activity for every seat-based tool and reclaim licenses with zero recent usage.",
        "Identify overlapping tools (e.g., multiple project trackers, form builders, or AI seats) for consolidation."
      ]
    },
    {
      "stepTitle": "Calendar Auto-Renewal Opt-Out Deadlines",
      "actions": [
        "Log every contract's notice deadline and send non-renewal/renegotiation notice immediately to preserve leverage.",
        "Assign a single internal owner per vendor responsible for renewal sign-off."
      ]
    },
    {
      "stepTitle": "Execute Structured Renewal Negotiation",
      "actions": [
        "Request a right-sized seat count, removal of auto-uplift clauses (e.g., 7-10% annual escalators), and 15-30% discount.",
        "Present credible competitive alternatives and align timing with the vendor's quarter-end close."
      ]
    },
    {
      "stepTitle": "Track Realized Savings and Governance",
      "actions": [
        "Document annualized cash savings (eliminated + renegotiated) against baseline spend.",
        "Require CFO/finance pre-approval and virtual single-vendor cards for all new subscriptions."
      ]
    }
  ],
  "rules": [
    "Annualized Savings = (Prior Annual Run-Rate - New Contract Annual Run-Rate) + Reclaimed Unused Seats Value.",
    "Send written notice >= 15 days BEFORE the contractual opt-out deadline (typically 30-60 days pre-renewal).",
    "Never accept uncapped annual renewal uplifts; cap increases at <= 3-5% or CPI."
  ],
  "pitfalls": [
    "Missing a 60-day auto-renewal notice window and getting locked into another year at a 10% price hike.",
    "Negotiating a 10% unit discount while still paying for 40% unused zombie seats.",
    "Signing a 3-year lock-in for a startup tool whose headcount or workflow needs may shrink."
  ],
  "checklist": [
    "Master SaaS & Vendor Spend Inventory ranked by annual cost",
    "Seat utilization and tool consolidation savings worksheet",
    "Renewal calendar with 60/90-day opt-out alert dates",
    "Vendor negotiation playbook and realized savings tracker"
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
