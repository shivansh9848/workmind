import unittest
from dataclasses import replace

from workmind.agent.executor import investigate
from workmind.agent.verifier import Verdict
from workmind.memory.store import IssueHistory
from workmind.retrieval.evidence import Checklist, Decision, Issue


class ReleaseTests(unittest.TestCase):
    def test_release_requires_both_gates(self):
        plan = Checklist("Atlas", "PAY-184", "lead")
        ticket = Issue(plan.issue, "Rohan", False, "CR-91", 1)
        closed = replace(ticket, resolved=True, revision=2)
        full = Decision(ticket.change, plan.approver, "full", 2)
        pilot = replace(full, scope="pilot", revision=1)
        history = IssueHistory()
        for issue, messages, expected in [
            (ticket, [full], Verdict.BLOCKED),
            (closed, [], Verdict.UNKNOWN),
            (closed, [pilot], Verdict.BLOCKED),
            (closed, [full, pilot], Verdict.READY),
        ]:
            result = investigate(plan, {plan.issue: issue}, messages, history)
            self.assertEqual(result.verdict, expected)
        with self.assertRaises(LookupError):
            investigate(plan, {}, [full], history)
