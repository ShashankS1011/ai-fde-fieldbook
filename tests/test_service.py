import unittest

from fde.__main__ import evaluate, read_fixture
from fde.service import advise


class RunbookPolicyTests(unittest.TestCase):
    def setUp(self):
        self.runbooks = read_fixture("runbooks.json")

    def test_identical_question_uses_each_tenants_runbook(self):
        self.assertEqual(advise("cedar", "blur", self.runbooks)["citation"], "rb-01")
        self.assertEqual(advise("maple", "blur", self.runbooks)["citation"], "rb-04")

    def test_unknown_tenant_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unknown tenant"):
            advise("unknown", "blur", self.runbooks)

    def test_fixture_comparison(self):
        report, passed = evaluate(self.runbooks, read_fixture("evaluation.json"))
        self.assertTrue(passed, report)
        self.assertLess(report["always_escalate_exact_matches"],
                        report["runbook_policy_exact_matches"])

    def test_empty_fixture_fails_gate(self):
        _, passed = evaluate(self.runbooks, [])
        self.assertFalse(passed)
