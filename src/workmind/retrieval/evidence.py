"""Source records for the offline release workflow."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Checklist:
    project: str
    issue: str
    approver: str


@dataclass(frozen=True)
class Issue:
    key: str
    owner: str
    resolved: bool
    change: str
    revision: int


@dataclass(frozen=True)
class Decision:
    change: str
    sender: str
    scope: str
    revision: int
