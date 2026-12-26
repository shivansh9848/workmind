import unittest
from dataclasses import replace

from workmind.memory.store import IssueHistory
from workmind.retrieval.evidence import Issue


class MemoryTests(unittest.TestCase):
    def test_history_is_monotonic_and_idempotent(self):
        history = IssueHistory()
        first = Issue("PAY-184", "Rohan", False, "CR-91", 1)
        last = replace(first, revision=2, resolved=True)
        for item in (first, first, last):
            history.record(item)
        for invalid in (first, replace(last, owner="Other")):
            with self.assertRaises(ValueError):
                history.record(invalid)
        self.assertEqual(history.versions(first.key), (first, last))
