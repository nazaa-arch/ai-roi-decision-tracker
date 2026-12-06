"""Unit tests for ai_roi_tracker."""

import json
import tempfile
import unittest
from pathlib import Path

from ai_roi_tracker import (
    DecisionStep,
    ReadinessPillars,
    WorkflowAssessment,
    evaluate_workflow,
    render_markdown_report,
    sample_workflow,
)
from ai_roi_tracker.cli import main


class TestRoiTracker(unittest.TestCase):
    def test_sample_workflow_readiness_and_roi(self) -> None:
        wf = sample_workflow()
        ev = evaluate_workflow(wf)
        self.assertGreaterEqual(ev.readiness_score, 75.0)
        self.assertEqual(ev.readiness_tier, "Production-Ready")
        self.assertGreater(ev.hours_saved_per_month, 300.0)
        self.assertGreater(ev.net_monthly_benefit_usd, 10000.0)
        self.assertIsNotNone(ev.payback_months)
        self.assertEqual(ev.risk_flags, [])

        md = render_markdown_report(ev)
        self.assertIn("SME Credit Triage Copilot", md)
        self.assertIn("Production-Ready", md)

    def test_detects_unredesigned_workflow_and_missing_hitl(self) -> None:
        risky = WorkflowAssessment(
            initiative_name="Legacy Bolt-On Bot",
            team="Support",
            runs_per_month=50,
            hourly_cost_usd=20.0,
            monthly_ai_cost_usd=2000.0,
            implementation_cost_usd=5000.0,
            pillars=ReadinessPillars(
                leadership_alignment=30,
                workflow_redesign=25,
                data_feedback_loop=40,
                governance_ownership=35,
            ),
            steps=[
                DecisionStep(
                    name="Auto Refund Decision",
                    owner="",
                    pre_ai_hours=0.5,
                    post_ai_hours=0.6,
                    pre_rework_rate=0.1,
                    post_rework_rate=0.2,
                    high_stakes=True,
                    hitl_gate=False,
                    workflow_redesigned=False,
                )
            ],
        )
        ev = evaluate_workflow(risky)
        self.assertEqual(ev.readiness_tier, "High Failure Risk")
        self.assertIsNone(ev.payback_months)
        self.assertGreaterEqual(len(ev.risk_flags), 4)

    def test_cli_sample_and_evaluate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            wf_path = Path(tmp) / "workflow.json"
            self.assertEqual(main(["sample", "-o", str(wf_path)]), 0)
            self.assertTrue(wf_path.is_file())
            self.assertEqual(main(["evaluate", str(wf_path), "--format", "md"]), 0)


if __name__ == "__main__":
    unittest.main()
