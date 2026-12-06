import { NextRequest, NextResponse } from "next/server";
import { evaluateDecisionWorkflow, type DecisionStepInput, type ReadinessPillarsInput } from "@/lib/roi";

export async function POST(request: NextRequest) {
  try {
    const body = (await request.json()) as {
      runsPerMonth: number;
      hourlyCostUsd: number;
      monthlyAiCostUsd: number;
      implementationCostUsd: number;
      pillars: ReadinessPillarsInput;
      steps: DecisionStepInput[];
    };
    const evaluation = evaluateDecisionWorkflow(body);
    return NextResponse.json(evaluation);
  } catch {
    return NextResponse.json({ error: "Invalid workflow evaluation payload" }, { status: 400 });
  }
}
