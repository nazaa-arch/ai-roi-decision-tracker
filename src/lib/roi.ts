export interface DecisionStepInput {
  name: string;
  owner: string;
  preAiHours: number;
  postAiHours: number;
  preReworkRate: number;
  postReworkRate: number;
  highStakes: boolean;
  hitlGate: boolean;
  workflowRedesigned: boolean;
}

export interface ReadinessPillarsInput {
  leadershipAlignment: number;
  workflowRedesign: number;
  dataFeedbackLoop: number;
  governanceOwnership: number;
}

export interface WorkflowEvaluationResult {
  readinessScore: number;
  readinessTier: "Production-Ready" | "Needs Workflow Redesign" | "High Failure Risk";
  hoursSavedPerMonth: number;
  netMonthlyBenefitUsd: number;
  paybackMonths: number | null;
  annualizedRoiPct: number;
  riskFlags: string[];
}

export function evaluateDecisionWorkflow(params: {
  runsPerMonth: number;
  hourlyCostUsd: number;
  monthlyAiCostUsd: number;
  implementationCostUsd: number;
  pillars: ReadinessPillarsInput;
  steps: DecisionStepInput[];
}): WorkflowEvaluationResult {
  const clamp = (n: number) => Math.max(0, Math.min(100, n));
  const readinessScore = Number(
    (
      0.35 * clamp(params.pillars.workflowRedesign) +
      0.25 * clamp(params.pillars.leadershipAlignment) +
      0.2 * clamp(params.pillars.governanceOwnership) +
      0.2 * clamp(params.pillars.dataFeedbackLoop)
    ).toFixed(1)
  );

  const readinessTier =
    readinessScore >= 75
      ? "Production-Ready"
      : readinessScore >= 50
        ? "Needs Workflow Redesign"
        : "High Failure Risk";

  const preEff = params.steps.reduce((acc, s) => acc + s.preAiHours * (1 + Math.max(0, s.preReworkRate)), 0);
  const postEff = params.steps.reduce((acc, s) => acc + s.postAiHours * (1 + Math.max(0, s.postReworkRate)), 0);
  const hoursSavedPerMonth = Number(((preEff - postEff) * Math.max(0, params.runsPerMonth)).toFixed(2));

  const grossSavings = hoursSavedPerMonth * Math.max(0, params.hourlyCostUsd);
  const netMonthlyBenefitUsd = Number((grossSavings - Math.max(0, params.monthlyAiCostUsd)).toFixed(2));
  const paybackMonths =
    netMonthlyBenefitUsd > 0 && params.implementationCostUsd > 0
      ? Number((params.implementationCostUsd / netMonthlyBenefitUsd).toFixed(1))
      : netMonthlyBenefitUsd > 0
        ? 0
        : null;

  const totalAnnualCost = Math.max(1, params.implementationCostUsd + params.monthlyAiCostUsd * 12);
  const annualizedRoiPct = Number((((grossSavings * 12 - totalAnnualCost) / totalAnnualCost) * 100).toFixed(1));

  const riskFlags: string[] = [];
  if (params.pillars.workflowRedesign < 50) {
    riskFlags.push("Workflow not redesigned: bolting AI onto legacy decision steps.");
  }
  if (params.pillars.leadershipAlignment < 50) {
    riskFlags.push("Low leadership alignment: KPIs and decision authority remain unchanged.");
  }
  for (const step of params.steps) {
    if (!step.owner.trim()) {
      riskFlags.push(`Step '${step.name}' has no accountable decision owner.`);
    }
    if (step.highStakes && !step.hitlGate) {
      riskFlags.push(`High-stakes step '${step.name}' lacks a human-in-the-loop gate.`);
    }
  }

  return {
    readinessScore,
    readinessTier,
    hoursSavedPerMonth,
    netMonthlyBenefitUsd,
    paybackMonths,
    annualizedRoiPct,
    riskFlags,
  };
}
