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
