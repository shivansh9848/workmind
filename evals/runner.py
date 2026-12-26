"""Run from the repository root with python -m evals.runner after pip install -e ."""

import json
from pathlib import Path

from workmind.agent.executor import investigate
from workmind.memory.store import IssueHistory
from workmind.retrieval.evidence import Checklist, Decision, Issue

from .metrics import summarize


def main() -> int:
    plan = Checklist("Atlas", "PAY-184", "lead")
    dataset = Path(__file__).with_name("dataset.jsonl")
    results = []
    for line in dataset.read_text(encoding="utf-8").splitlines():
        case = json.loads(line)
        ticket = Issue(plan.issue, "Priya", case["resolved"], "CR-91", 1)
        messages = []
        if case["scope"] is not None:
            messages.append(Decision(
                case.get("change", ticket.change),
                case.get("sender", plan.approver),
                case["scope"],
                1,
            ))
        report = investigate(plan, {ticket.key: ticket}, messages, IssueHistory())
        expected, actual = case["expected"], report.verdict.name
        results.append((expected, actual))
        if actual != expected:
            print(f"FAIL {case['name']}: expected {expected}, got {actual}")
    print(summarize(results))
    return int(not results or any(a != b for a, b in results))


if __name__ == "__main__":
    raise SystemExit(main())
