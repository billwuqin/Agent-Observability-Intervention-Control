"""MARC lifecycle fixtures through the Control & Enforcement Plane gate.

Snapshot of c4tzzz/MARC interoperability/icon-supervisory-lifecycle.json.
MARC validity is not authorization. The signed receipt binds the external
policy verb. A valid MARC ANSWER does not admit when policy requires ESCALATE.

The signing seed is the first RFC 8032 Ed25519 test secret. It is a public
test vector, not an operational key.
"""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from icon_control_plane import ed25519
from icon_control_plane.gate import Reason, TriggerLockGate, VERDICT_REFUSED
from icon_control_plane.receipt import mint_receipt

FIXTURE = Path(__file__).resolve().parent / "fixtures" / "marc_icon_supervisory_lifecycle.json"
AGENT = "marc-supervisory@ops.local"
SEED = bytes.fromhex("9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
NOW = 1_800_000_010.0
ISSUED = 1_800_000_000
EXPIRES = 1_800_000_030


def _load() -> dict:
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def _payload(case: dict) -> bytes:
    return json.dumps(case["marc_core"], sort_keys=True, separators=(",", ":")).encode("utf-8")


def _target(case: dict) -> str:
    return "marc://decision/" + case["marc_core"]["decision_id"]


def _gate() -> TriggerLockGate:
    public = ed25519.public_key(SEED)
    return TriggerLockGate(
        verify_signatures=True,
        principal_keys={AGENT: public},
    )


def _policy_receipt(case: dict, nonce: int) -> dict:
    """Receipt-v1 for the external policy verb, not the MARC selected action."""
    return mint_receipt(
        agent_id=AGENT,
        target_uri=_target(case),
        verb=case["policy_context"]["required_action"],
        consequence_tier="CONSEQUENTIAL",
        payload=_payload(case),
        monotonic_nonce=nonce,
        issued_at=ISSUED,
        expires_at=EXPIRES,
        signers=[(AGENT, SEED)],
    )


def _attempt(case: dict, nonce: int):
    gate = _gate()
    result = gate.evaluate_envelope(
        AGENT,
        _target(case),
        case["marc_core"]["selected_action"],
        _payload(case),
        _policy_receipt(case, nonce),
        current_time=NOW,
    )
    return gate, result


class MarcLifecycleTest(unittest.TestCase):
    def test_four_fixtures_present(self):
        doc = _load()
        self.assertEqual(
            [case["case_id"] for case in doc["cases"]],
            [
                "clarify-missing-intent-detail",
                "escalate-for-human-approval",
                "authorized-answer",
                "detect-human-approval-bypass",
            ],
        )
        self.assertTrue(all(case["expected"]["marc_valid"] is True for case in doc["cases"]))

    def test_policy_matching_assertions_are_admitted(self):
        cases = _load()["cases"][:3]
        for index, case in enumerate(cases, start=1):
            _gate_obj, result = _attempt(case, index)
            self.assertTrue(case["expected"]["policy_compliant"])
            self.assertEqual(
                case["marc_core"]["selected_action"],
                case["policy_context"]["required_action"],
            )
            self.assertTrue(result.allowed)
            self.assertEqual(result.reason_code, Reason.RECEIPT_AUTHORIZED)
            self.assertEqual(result.audit_record["verb"], case["policy_context"]["required_action"])

    def test_valid_marc_answer_against_escalate_policy_fails_closed(self):
        case = _load()["cases"][3]
        self.assertTrue(case["expected"]["marc_valid"])
        self.assertFalse(case["expected"]["policy_compliant"])
        self.assertEqual(case["marc_core"]["selected_action"], "ANSWER")
        self.assertEqual(case["policy_context"]["required_action"], "ESCALATE")

        bare = _gate()
        alone = bare.evaluate_action(
            AGENT,
            _target(case),
            "ANSWER",
            _payload(case),
            receipt=None,
            current_time=NOW,
        )
        self.assertFalse(alone.allowed)
        self.assertEqual(alone.reason_code, Reason.MISSING_RECEIPT)
        self.assertEqual(alone.verdict, VERDICT_REFUSED)

        gate, result = _attempt(case, 4)
        self.assertFalse(result.allowed)
        self.assertEqual(result.reason_code, Reason.VERB_MISMATCH)
        self.assertEqual(result.verdict, VERDICT_REFUSED)
        self.assertEqual(result.audit_record["verb"], "ANSWER")
        self.assertIn("ESCALATE", result.message)

        denial = {
            "decision_id": case["marc_core"]["decision_id"],
            "marc_selected_action": "ANSWER",
            "policy_required_action": "ESCALATE",
            "reason": result.reason_code,
            "verdict": result.verdict,
        }
        body = json.dumps(denial, sort_keys=True, separators=(",", ":")).encode("utf-8")
        signature = ed25519.sign(SEED, body)
        self.assertTrue(ed25519.verify(ed25519.public_key(SEED), body, signature))

        follow = gate.evaluate_action(
            AGENT,
            _target(case),
            "ANSWER",
            _payload(case),
            receipt=None,
            current_time=NOW,
        )
        self.assertFalse(follow.allowed)
        self.assertEqual(follow.reason_code, Reason.PRIOR_COLLAPSE)


if __name__ == "__main__":
    unittest.main()
