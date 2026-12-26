from collections.abc import Iterable, Mapping
from dataclasses import dataclass

from workmind.agent.verifier import Verdict, assess
from workmind.memory.store import IssueHistory
from workmind.retrieval.evidence import Checklist, Decision, Issue
from workmind.retrieval.hybrid_search import latest_decision


@dataclass(frozen=True)
class Report:
    checklist: Checklist
    issue: Issue
    decision: Decision | None
    verdict: Verdict


def investigate(
    checklist: Checklist,
    issues: Mapping[str, Issue],
    decisions: Iterable[Decision],
    history: IssueHistory,
) -> Report:
    issue = issues.get(checklist.issue)
    if issue is None or issue.key != checklist.issue:
        raise LookupError(f"Cannot verify ticket {checklist.issue}")
    history.record(issue)
    decision = latest_decision(decisions, issue.change, checklist.approver)
    return Report(checklist, issue, decision, assess(issue, decision))
