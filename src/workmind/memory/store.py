"""In-memory history scoped to one demo session."""

from workmind.memory.freshness import validate_refresh
from workmind.retrieval.evidence import Issue


class IssueHistory:
    def __init__(self) -> None:
        self._records: dict[str, list[Issue]] = {}

    def versions(self, key: str) -> tuple[Issue, ...]:
        return tuple(self._records.get(key, ()))

    def record(self, issue: Issue) -> None:
        records = self._records.setdefault(issue.key, [])
        previous = records[-1] if records else None
        validate_refresh(previous, issue)
        if issue != previous:
            records.append(issue)
