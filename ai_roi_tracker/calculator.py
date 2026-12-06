"""Readiness scoring, ROI math, and anti-pattern risk detection."""

from __future__ import annotations

from .models import DecisionStep, ReadinessPillars, WorkflowAssessment, WorkflowEvaluation


def _clamp_score(value: int) -> int:
    return max(0, min(100, int(value)))


def evaluate_workflow(assessment: WorkflowAssessment) -> WorkflowEvaluation:
    """Evaluate organizational readiness and pre/post-AI business ROI."""
    pillars = assessment.pillars
    readiness_score = round(
        0.35 * _clamp_score(pillars.workflow_redesign)
        + 0.25 * _clamp_score(pillars.leadership_alignment)
        + 0.20 * _clamp_score(pillars.governance_ownership)
        + 0.20 * _clamp_score(pillars.data_feedback_loop),
        1,
    )

    if readiness_score >= 75:
        tier = "Production-Ready"
    elif readiness_score >= 50:
        tier = "Needs Workflow Redesign"
    else:
        tier = "High Failure Risk"

    pre_hours_per_run = sum(max(0.0, s.pre_ai_hours) for s in assessment.steps)
    post_hours_per_run = sum(max(0.0, s.post_ai_hours) for s in assessment.steps)

    effective_pre = sum(s.pre_ai_hours * (1.0 + max(0.0, s.pre_rework_rate)) for s in assessment.steps)
    effective_post = sum(s.post_ai_hours * (1.0 + max(0.0, s.post_rework_rate)) for s in assessment.steps)

    runs = max(0, assessment.runs_per_month)
    hours_saved_per_month = round((effective_pre - effective_post) * runs, 2)

    avg_pre_rework = (
        sum(s.pre_rework_rate for s in assessment.steps) / len(assessment.steps)
        if assessment.steps
        else 0.0
    )
    avg_post_rework = (
        sum(s.post_rework_rate for s in assessment.steps) / len(assessment.steps)
        if assessment.steps
        else 0.0
    )
    rework_reduction_pct = (
        round(((avg_pre_rework - avg_post_rework) / avg_pre_rework) * 100.0, 1)
        if avg_pre_rework > 0
        else 0.0
    )

    gross_monthly_savings = round(hours_saved_per_month * max(0.0, assessment.hourly_cost_usd), 2)
    net_monthly_benefit = round(gross_monthly_savings - max(0.0, assessment.monthly_ai_cost_usd), 2)

    if net_monthly_benefit > 0 and assessment.implementation_cost_usd > 0:
        payback_months: float | None = round(assessment.implementation_cost_usd / net_monthly_benefit, 1)
    elif net_monthly_benefit > 0 and assessment.implementation_cost_usd <= 0:
        payback_months = 0.0
    else:
        payback_months = None

    total_annual_cost = max(1.0, assessment.implementation_cost_usd + assessment.monthly_ai_cost_usd * 12.0)
    annual_gross = gross_monthly_savings * 12.0
    annualized_roi_pct = round(((annual_gross - total_annual_cost) / total_annual_cost) * 100.0, 1)

    risk_flags: list[str] = []
    if pillars.workflow_redesign < 50:
        risk_flags.append("Workflow not redesigned: bolting AI onto legacy decision steps.")
    if pillars.leadership_alignment < 50:
        risk_flags.append("Low leadership alignment: KPIs and decision authority remain unchanged.")
    for step in assessment.steps:
        if not step.owner.strip():
            risk_flags.append(f"Step '{step.name}' has no accountable decision owner.")
        if step.high_stakes and not step.hitl_gate:
            risk_flags.append(f"High-stakes step '{step.name}' lacks a human-in-the-loop (HITL) gate.")
        if not step.workflow_redesigned and step.post_ai_hours >= step.pre_ai_hours:
            risk_flags.append(f"Step '{step.name}' shows zero cycle-time gain without workflow redesign.")
    if pre_hours_per_run > 0 and post_hours_per_run > pre_hours_per_run:
        risk_flags.append("Post-AI cycle time exceeds baseline pre-AI time.")

    return WorkflowEvaluation(
        initiative_name=assessment.initiative_name,
        readiness_score=readiness_score,
        readiness_tier=tier,
        hours_saved_per_month=hours_saved_per_month,
        rework_reduction_pct=rework_reduction_pct,
        gross_monthly_savings_usd=gross_monthly_savings,
        net_monthly_benefit_usd=net_monthly_benefit,
        payback_months=payback_months,
        annualized_roi_pct=annualized_roi_pct,
        risk_flags=risk_flags,
    )


def render_markdown_report(evaluation: WorkflowEvaluation) -> str:
    """Format WorkflowEvaluation as an executive Markdown brief."""
    payback = f"{evaluation.payback_months} months" if evaluation.payback_months is not None else "No payback (negative net benefit)"
    lines = [
        f"# AI Decision-Workflow & ROI Brief — {evaluation.initiative_name}",
        "",
        f"- **Readiness Score**: {evaluation.readiness_score}/100 ({evaluation.readiness_tier})",
        f"- **Hours Saved / Month**: {evaluation.hours_saved_per_month} hrs",
        f"- **Rework Reduction**: {evaluation.rework_reduction_pct}%",
        f"- **Net Monthly Benefit**: ${evaluation.net_monthly_benefit_usd}",
        f"- **Payback Period**: {payback}",
        f"- **Annualized ROI**: {evaluation.annualized_roi_pct}%",
        "",
        "## Governance & Adoption Risk Flags",
        "",
    ]
    if evaluation.risk_flags:
        lines.extend(f"- {flag}" for flag in evaluation.risk_flags)
    else:
        lines.append("- None detected.")
    return "\n".join(lines)


def sample_workflow() -> WorkflowAssessment:
    """Create a realistic sample credit-underwriting / ops decision workflow."""
    return WorkflowAssessment(
        initiative_name="SME Credit Triage Copilot",
        team="Risk & Credit Ops",
        runs_per_month=180,
        hourly_cost_usd=35.0,
        monthly_ai_cost_usd=450.0,
        implementation_cost_usd=6000.0,
        pillars=ReadinessPillars(
            leadership_alignment=85,
            workflow_redesign=80,
            data_feedback_loop=75,
            governance_ownership=82,
        ),
        steps=[
            DecisionStep(
                name="Document Extraction & Verification",
                owner="Credit Analyst Lead",
                pre_ai_hours=1.5,
                post_ai_hours=0.35,
                pre_rework_rate=0.20,
                post_rework_rate=0.06,
                high_stakes=False,
                hitl_gate=True,
                workflow_redesigned=True,
            ),
            DecisionStep(
                name="Risk Scoring & Exception Approval",
                owner="Credit Committee",
                pre_ai_hours=1.2,
                post_ai_hours=0.55,
                pre_rework_rate=0.15,
                post_rework_rate=0.05,
                high_stakes=True,
                hitl_gate=True,
                workflow_redesigned=True,
            ),
        ],
    )
