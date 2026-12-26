import unittest
from dataclasses import replace

from workmind.retrieval.evidence import Decision
from workmind.retrieval.hybrid_search import latest_decision


class RetrievalTests(unittest.TestCase):
    def test_scope_and_sender(self):
        valid = Decision("CR-91", "lead", "pilot", 2)
        items = [
            replace(valid, sender="other", revision=4),
            replace(valid, change="CR-92", revision=3),
            valid,
            replace(valid, scope="full", revision=1),
        ]
        self.assertEqual(latest_decision(items, "CR-91", "lead"), valid)

    def test_conflicting_decisions(self):
        one = Decision("CR-91", "lead", "pilot", 1)
        conflict = replace(one, scope="full")
        self.assertIsNone(latest_decision([one, conflict], "CR-91", "lead"))
