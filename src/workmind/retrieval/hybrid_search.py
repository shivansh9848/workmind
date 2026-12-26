"""Exact identifier matching for structured release evidence."""

from collections.abc import Iterable

from workmind.retrieval.evidence import Decision


def latest_decision(
    decisions: Iterable[Decision], change: str, approver: str
) -> Decision | None:
    matches = [
        item for item in decisions
        if item.change == change and item.sender == approver
    ]
    if not matches:
        return None

    version = max(item.revision for item in matches)
    latest = {item for item in matches if item.revision == version}
    # Conflicting records at the same revision require human review.
    return latest.pop() if len(latest) == 1 else None
