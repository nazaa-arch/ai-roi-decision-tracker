"use client";

import { useMemo, useState } from "react";
import { evaluateDecisionWorkflow, type DecisionStepInput } from "@/lib/roi";

const INITIAL_STEPS: DecisionStepInput[] = [
  {
    name: "Document Extraction & Verification",
    owner: "Ops Lead",
    preAiHours: 1.5,
    postAiHours: 0.35,
    preReworkRate: 0.2,
    postReworkRate: 0.06,
    highStakes: false,
    hitlGate: true,
    workflowRedesigned: true,
  },
  {
    name: "Exception & Credit Approval",
    owner: "Risk Manager",
    preAiHours: 1.2,
    postAiHours: 0.55,
    preReworkRate: 0.15,
    postReworkRate: 0.05,
    highStakes: true,
    hitlGate: true,
    workflowRedesigned: true,
  },
];

export default function HomePage() {
  const [workflowRedesign, setWorkflowRedesign] = useState(80);
  const [leadershipAlignment, setLeadershipAlignment] = useState(85);
  const [governanceOwnership, setGovernanceOwnership] = useState(82);
  const [dataFeedbackLoop, setDataFeedbackLoop] = useState(75);
  const [runsPerMonth, setRunsPerMonth] = useState(180);

  const result = useMemo(
    () =>
      evaluateDecisionWorkflow({
        runsPerMonth,
        hourlyCostUsd: 35,
        monthlyAiCostUsd: 450,
        implementationCostUsd: 6000,
        pillars: {
          workflowRedesign,
          leadershipAlignment,
          governanceOwnership,
          dataFeedbackLoop,
        },
        steps: INITIAL_STEPS,
      }),
    [workflowRedesign, leadershipAlignment, governanceOwnership, dataFeedbackLoop, runsPerMonth]
  );

  return (
    <main style={{ maxWidth: 1080, margin: "0 auto", padding: "32px 20px" }}>
      <h1 style={{ fontSize: 28, marginBottom: 8 }}>AI ROI &amp; Decision-Workflow Readiness Tracker</h1>
      <p style={{ color: "#94a3b8", marginBottom: 24 }}>
        Avoid the 80% AI initiative failure trap by mapping decision ownership, workflow redesign, and pre/post-AI ROI.
      </p>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 20 }}>
        <section style={{ background: "#111827", border: "1px solid #1e293b", borderRadius: 10, padding: 18 }}>
          <h2 style={{ marginTop: 0, fontSize: 18 }}>Organizational Readiness Pillars</h2>
          <label style={{ display: "block", marginBottom: 12 }}>
            Workflow Redesign ({workflowRedesign}/100)
            <input type="range" min={0} max={100} value={workflowRedesign} onChange={(e) => setWorkflowRedesign(Number(e.target.value))} style={{ width: "100%" }} />
          </label>
          <label style={{ display: "block", marginBottom: 12 }}>
            Leadership Alignment ({leadershipAlignment}/100)
            <input type="range" min={0} max={100} value={leadershipAlignment} onChange={(e) => setLeadershipAlignment(Number(e.target.value))} style={{ width: "100%" }} />
          </label>
          <label style={{ display: "block", marginBottom: 12 }}>
            Governance &amp; Ownership ({governanceOwnership}/100)
            <input type="range" min={0} max={100} value={governanceOwnership} onChange={(e) => setGovernanceOwnership(Number(e.target.value))} style={{ width: "100%" }} />
          </label>
          <label style={{ display: "block", marginBottom: 12 }}>
            Data Feedback Loop ({dataFeedbackLoop}/100)
            <input type="range" min={0} max={100} value={dataFeedbackLoop} onChange={(e) => setDataFeedbackLoop(Number(e.target.value))} style={{ width: "100%" }} />
          </label>
          <label style={{ display: "block" }}>
            Workflow Runs / Month
            <input type="number" value={runsPerMonth} onChange={(e) => setRunsPerMonth(Number(e.target.value))} style={{ width: "100%", padding: 8, marginTop: 4, background: "#0f172a", color: "#fff", border: "1px solid #334155" }} />
          </label>
        </section>

        <section style={{ background: "#111827", border: "1px solid #1e293b", borderRadius: 10, padding: 18 }}>
          <h2 style={{ marginTop: 0, fontSize: 18 }}>Readiness &amp; ROI Summary</h2>
          <div style={{ fontSize: 30, fontWeight: 700 }}>{result.readinessScore}/100 — {result.readinessTier}</div>
          <ul style={{ lineHeight: 1.8, color: "#cbd5e1" }}>
            <li>Hours Saved / Month: <strong>{result.hoursSavedPerMonth} hrs</strong></li>
            <li>Net Monthly Benefit: <strong>${result.netMonthlyBenefitUsd}</strong></li>
            <li>Payback Period: <strong>{result.paybackMonths !== null ? `${result.paybackMonths} months` : "N/A"}</strong></li>
            <li>Annualized ROI: <strong>{result.annualizedRoiPct}%</strong></li>
          </ul>
          <h3 style={{ fontSize: 15 }}>Risk Flags</h3>
          {result.riskFlags.length === 0 ? (
            <p style={{ color: "#34d399" }}>No governance or workflow anti-patterns detected.</p>
          ) : (
            <ul style={{ color: "#fca5a5" }}>
              {result.riskFlags.map((flag) => (
                <li key={flag}>{flag}</li>
              ))}
            </ul>
          )}
        </section>
      </div>
    </main>
  );
}
