"""Run with python -m workmind.main from src/."""

from dataclasses import replace

from workmind.agent.executor import investigate
from workmind.agent.generator import render
from workmind.memory.store import IssueHistory
from workmind.retrieval.evidence import Checklist, Decision, Issue


def main() -> None:
    history = IssueHistory()
    checklist = Checklist("Atlas", "PAY-184", "release-manager")
    opened = Issue("PAY-184", "Rohan", False, "CR-91", 1)
    closed = replace(opened, owner="Priya", resolved=True, revision=2)
    pilot = Decision("CR-91", "release-manager", "pilot", 1)
    full = replace(pilot, scope="full", revision=2)

    for ticket, messages in [
        (opened, [pilot]),
        (closed, [pilot]),
        (closed, [pilot, full]),
    ]:
        report = investigate(checklist, {ticket.key: ticket}, messages, history)
        print(render(report), end="\n\n")


if __name__ == "__main__":
    main()
