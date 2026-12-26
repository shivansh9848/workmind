from enum import StrEnum

from workmind.retrieval.evidence import Decision, Issue


class Verdict(StrEnum):
    READY = "Ready for full launch"
    BLOCKED = "Full launch blocked"
    UNKNOWN = "Insufficient evidence"


def assess(issue: Issue, decision: Decision | None) -> Verdict:
    if not issue.resolved:
        return Verdict.BLOCKED
    if decision is None or decision.change != issue.change:
        return Verdict.UNKNOWN
    if decision.scope == "full":
        return Verdict.READY
    if decision.scope in {"pilot", "denied"}:
        return Verdict.BLOCKED
    return Verdict.UNKNOWN
