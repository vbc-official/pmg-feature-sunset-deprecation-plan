#!/usr/bin/env python3
"""Python runner and input validator for pmg-feature-sunset-deprecation-plan."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "268",
  "slug": "pmg-feature-sunset-deprecation-plan",
  "title": "Gracefully Deprecating Legacy Features Without Breaking Trust",
  "description": "Plans and executes low-friction feature deprecations and legacy sunsets using usage impact audits, migration paths, phased communication timelines, and safe shutdown verification.",
  "category": "Product Management & Agile",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Feature & Maintenance Cost",
      "detail": "What is being sunset, why it is costly or obsolete, and what replaces it (if anything)."
    },
    {
      "field": "Active Usage & Revenue Exposure",
      "detail": "Count of active accounts/users in the last 90 days, API call volume, and total ARR tied to those accounts."
    },
    {
      "field": "Contractual / SLA Commitments",
      "detail": "Enterprise contract terms, API deprecation policies, or compliance data-retention obligations."
    },
    {
      "field": "Target Sunset Date",
      "detail": "Desired end-of-life (EOL) date and engineering cleanup timeline."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Audit Usage, Revenue, and Edge Dependencies",
      "actions": [
        "Pull 90-day usage telemetry segmented by plan tier, ARR, and frequency (daily critical vs. accidental clicks).",
        "Identify any automated webhooks, API integrations, or exported reports that will break on shutdown."
      ]
    },
    {
      "stepTitle": "Design the Migration Path and Support Plan",
      "actions": [
        "Document step-by-step migration instructions from old workflow to new replacement (or clean data export if no replacement).",
        "Assign high-touch Customer Success outreach for top-ARR affected accounts before any mass email."
      ]
    },
    {
      "stepTitle": "Set Phased Timeline and Notice Windows",
      "actions": [
        "Phase 1: Stop onboarding new users (hide from new accounts immediately). Phase 2: Announce deprecation with clear EOL date.",
        "Phase 3: In-app countdown banners and deprecation headers. Phase 4: Soft disable (feature-flagged off, reversible for 14 days). Phase 5: Hard code/data removal."
      ]
    },
    {
      "stepTitle": "Execute Multi-Channel Communications",
      "actions": [
        "Send targeted emails to actual active users and account admins (avoid spamming unaffected users).",
        "Add contextual in-app banners directly inside the legacy feature linking to the migration guide."
      ]
    },
    {
      "stepTitle": "Soft-Disable, Monitor, and Clean Up",
      "actions": [
        "Flip the kill-switch flag at EOL while keeping a 14-day emergency rollback window for missed critical workflows.",
        "After zero escalations, remove dead code, database tables, and docs, and publish a closing note."
      ]
    }
  ],
  "rules": [
    "Notice Window Standard: Minimum 30 days notice for low-impact UI features; 90 to 180 days for paid workflows or public APIs.",
    "High-Touch Threshold: Any affected account representing > 1% of ARR or > $10k/yr gets personal CS/AM outreach 2 weeks before mass comms.",
    "Soft-Disable Buffer: Always run a 14-day feature-flagged soft disable before irreversible data or schema deletion.",
    "Data Export Guarantee: Users must always be able to export their historical data before hard shutdown."
  ],
  "pitfalls": [
    "Judging usage by total clicks without checking whether a single $100k enterprise customer relies on it for month-end close.",
    "Sending generic 'We're sunsetting X' emails without explaining the replacement or migration steps.",
    "Deleting backend code on day 1 without a soft-disable buffer, turning a missed dependency into a Sev-1 outage.",
    "Forgetting to remove dead documentation and help articles, confusing new users."
  ],
  "checklist": [
    "90-day usage and ARR exposure audit of affected accounts.",
    "Step-by-step customer migration guide and data export path.",
    "Phased deprecation timeline (Hide -> Announce -> Warn -> Soft Disable -> Hard Delete).",
    "Targeted email, in-app banner, and CS outreach scripts."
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
