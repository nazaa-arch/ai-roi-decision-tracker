"""CLI entrypoint for ai-roi-decision-tracker."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from .calculator import evaluate_workflow, render_markdown_report, sample_workflow
from .models import DecisionStep, ReadinessPillars, WorkflowAssessment


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-roi-tracker",
        description="Evaluate organizational decision-workflow readiness and pre/post-AI ROI.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sample_cmd = sub.add_parser("sample", help="Emit a sample workflow JSON file.")
    sample_cmd.add_argument("--output", "-o", help="Destination JSON file.")

    eval_cmd = sub.add_parser("evaluate", help="Evaluate a workflow assessment JSON file.")
    eval_cmd.add_argument("workflow_json", help="Path to workflow JSON file.")
    eval_cmd.add_argument("--format", choices=["json", "md"], default="json")
    return parser


def _load_assessment(path: Path) -> WorkflowAssessment:
    raw = json.loads(path.read_text(encoding="utf-8"))
    pillars = ReadinessPillars(**raw["pillars"])
    steps = [DecisionStep(**s) for s in raw.get("steps", [])]
    return WorkflowAssessment(
        initiative_name=raw["initiative_name"],
        team=raw["team"],
        runs_per_month=int(raw["runs_per_month"]),
        hourly_cost_usd=float(raw["hourly_cost_usd"]),
        monthly_ai_cost_usd=float(raw["monthly_ai_cost_usd"]),
        implementation_cost_usd=float(raw["implementation_cost_usd"]),
        pillars=pillars,
        steps=steps,
    )


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "sample":
        payload = json.dumps(asdict(sample_workflow()), indent=2)
        if args.output:
            Path(args.output).write_text(payload, encoding="utf-8")
        else:
            print(payload)
        return 0

    wf_path = Path(args.workflow_json)
    if not wf_path.is_file():
        print(f"Error: file not found: {wf_path}", file=sys.stderr)
        return 2

    assessment = _load_assessment(wf_path)
    result = evaluate_workflow(assessment)
    if args.format == "md":
        print(render_markdown_report(result))
    else:
        print(json.dumps(result.to_dict(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
