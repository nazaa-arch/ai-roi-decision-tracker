"""Domain models for AI decision-workflow mapping and ROI tracking."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class DecisionStep:
    """Single step in an organizational decision workflow."""

    name: str
    owner: str
    pre_ai_hours: float
    post_ai_hours: float
    pre_rework_rate: float
    post_rework_rate: float
    high_stakes: bool = False
    hitl_gate: bool = True
    workflow_redesigned: bool = True


@dataclass
class ReadinessPillars:
    """Organizational readiness scores (0-100) addressing the 80% non-tech failure gap."""

    leadership_alignment: int
    workflow_redesign: int
    data_feedback_loop: int
    governance_ownership: int


@dataclass
class WorkflowAssessment:
    """Complete pre/post-AI workflow and financial cost definition."""

    initiative_name: str
    team: str
    runs_per_month: int
    hourly_cost_usd: float
    monthly_ai_cost_usd: float
    implementation_cost_usd: float
    pillars: ReadinessPillars
    steps: list[DecisionStep] = field(default_factory=list)


@dataclass
class WorkflowEvaluation:
    """Computed readiness score, business ROI metrics, and failure-risk flags."""

    initiative_name: str
    readiness_score: float
    readiness_tier: str
    hours_saved_per_month: float
    rework_reduction_pct: float
    gross_monthly_savings_usd: float
    net_monthly_benefit_usd: float
    payback_months: float | None
    annualized_roi_pct: float
    risk_flags: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
