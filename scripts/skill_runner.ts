import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
