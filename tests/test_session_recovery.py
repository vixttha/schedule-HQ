"""Focused incident regressions; synthetic facts never qualify a real host."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools.check import ROOT
from schedule_hq.adapters.observation import normalize_session_observation
from schedule_hq.history.reconcile import reconcile_session
from schedule_hq.session import (ROLES, host_timestamp, preflight, profile_digest,
                                 session_slots, validate_profile)

SLOT = "2026-12-02T02:42:17Z"
END = "2026-12-02T04:42:17Z"
A = "a" * 40

def profile(mode="engineering"):
    return {
        "schema_version": 1, "profile_kind": "completion-driven", "session_id": "fixture",
        "repository": "fixture/test-repo", "repository_id": 123, "baseline_sha": A,
        "report_timezone": "Etc/UTC", "mode": mode, "conversation_binding": "fixture-chat",
        "model": "fixture-model", "reasoning_effort": "medium",
        "scope": {"issues": [7], "paths": ["src/example.py"] if mode == "engineering" else [],
                  "new_confirmed_defects": False},
        "tasks": [{"role": role, "authority": "write-if-authorized"
                   if role == "development" and mode == "engineering" else "read-only",
                   "first_slot": SLOT, "interval_hours": 1} for role in ROLES],
    }

def readback(p):
    return {"repository": p["repository"], "repository_id": p["repository_id"],
            "baseline_sha": p["baseline_sha"], "approved_profile_digest": profile_digest(p),
            "tasks": [t | {"host_task_id": "fixture-" + t["role"], "enabled": False,
                          "thread_mode": "existing_chat", "conversation_binding": p["conversation_binding"],
                          "model": p["model"], "reasoning_effort": p["reasoning_effort"]}
                      for t in p["tasks"]]}

def event(**changes):
    return {"session_id": "fixture", "repository_id": 123, "role": "development",
            "provider": "fixture", "run_id": "run1", "attempt": 1, "sequence": 1,
            "observed_at": "2026-12-02T02:42:18.901234+00:00", "scheduled_at": SLOT,
            "started_at": "2026-12-02T02:40:23.364123+00:00",
            "completed_at": "2026-12-02T02:41:11.570861+00:00", "recorded_status": "completed"} | changes

class SessionProfile(unittest.TestCase):
    def test_productive_preflight_never_promotes_assertions(self):
        p = profile()
        for obs, verified in ((None, False), (readback(p), False), (readback(p), True)):
            result = preflight(p, obs, source_verified=verified)
            self.assertEqual(result["decision"], "BLOCKED")
            self.assertIn("LIVE_WRITER_ENFORCEMENT_UNQUALIFIED", result["blockers"])
            self.assertIn("LIVE_SHARED_STATE_UNQUALIFIED", result["blockers"])
            self.assertFalse(result["activation_performed"])
            self.assertFalse(result["engineering_authorized"])

    def test_read_only_requires_verified_exact_approval(self):
        p = profile("read-only")
        obs = readback(p)
        self.assertEqual(preflight(p, obs)["decision"], "BLOCKED")
        self.assertEqual(preflight(p, obs, source_verified=True)["decision"], "READY_READ_ONLY")
        p["scope"]["issues"].append(8)
        self.assertIn("APPROVAL_UNVERIFIED_OR_STALE", preflight(p, obs, source_verified=True)["blockers"])

    def test_readback_mismatch(self):
        p = profile("read-only")
        for field, value, reason in (
            ("repository_id", True, "REPOSITORY_MISMATCH"),
            ("repository", "fixture/other", "REPOSITORY_MISMATCH"),
            ("baseline_sha", "b" * 40, "BASELINE_MISMATCH"),
            ("approved_profile_digest", "wrong", "APPROVAL_UNVERIFIED_OR_STALE"),
            ("tasks", [], "TASK_READBACK_INCOMPLETE"),
        ):
            with self.subTest(field=field):
                obs = readback(p) | {field: value}
                self.assertIn(reason, preflight(p, obs, source_verified=True)["blockers"])

    def test_role_readback_mismatch(self):
        p = profile("read-only")
        for field, value, reason in (
            ("host_task_id", "fixture-handoff", "TASK_IDENTITY_MISMATCH"),
            ("role", "handoff", "TASK_IDENTITY_MISMATCH"),
            ("first_slot", "2026-12-02T02:42:00Z", "CADENCE_MISMATCH"),
            ("interval_hours", True, "CADENCE_MISMATCH"),
            ("authority", "write-if-authorized", "AUTHORITY_MISMATCH"),
            ("enabled", True, "TASK_NOT_STAGED_DISABLED"),
            ("thread_mode", "new_chat", "CONVERSATION_MISMATCH"),
            ("conversation_binding", "other-chat", "CONVERSATION_MISMATCH"),
            ("model", None, "MODEL_OR_EFFORT_UNVERIFIED"),
            ("reasoning_effort", "high", "MODEL_OR_EFFORT_UNVERIFIED"),
        ):
            with self.subTest(field=field):
                obs = readback(p)
                obs["tasks"][0][field] = value
                self.assertIn(reason, preflight(p, obs, source_verified=True)["blockers"])

    def test_explicit_scope_and_one_writer(self):
        for change in ({"issues": []}, {"paths": []}, {"paths": ["../escape"]},
                       {"issues": [True]}, {"issues": [7, 7]}, {"new_confirmed_defects": 1}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                p = profile()
                p["scope"].update(change)
                validate_profile(p)
        p = profile()
        p["scope"]["issues"] = []
        p["scope"]["new_confirmed_defects"] = True
        validate_profile(p)
        p["tasks"][1]["authority"] = "write-if-authorized"
        with self.assertRaises(ValueError):
            validate_profile(p)

    def test_invalid_profile(self):
        for change in ({"schema_version": True}, {"repository": "OWNER/REPO"},
                       {"repository_id": True}, {"baseline_sha": "main"}, {"mode": "automatic"},
                       {"conversation_binding": ""}, {"model": ""}, {"reasoning_effort": None},
                       {"tasks": []}, {"report_timezone": "../UTC"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                validate_profile(profile() | change)
        p = profile()
        p["tasks"][-1]["interval_hours"] = 4
        with self.assertRaises(ValueError):
            validate_profile(p)

    def test_five_hourly_exact_anchors(self):
        p = profile()
        for role in ROLES:
            self.assertEqual(session_slots(p, role, SLOT, END),
                             [SLOT, "2026-12-02T03:42:17Z"])
        self.assertEqual(session_slots(p, "release", "2026-12-02T02:42:18Z", END),
                         ["2026-12-02T03:42:17Z"])
        self.assertEqual(session_slots(p, "release", "2026-12-01T02:00:00Z", SLOT), [])
        with self.assertRaises(ValueError):
            session_slots(p, "development", SLOT, "2026-12-12T00:00:00Z")

    def test_staggered_profile_anchor_preserves_fraction(self):
        p = profile()
        p["tasks"][1]["first_slot"] = "2026-12-01T21:55:17.123456-05:00"
        self.assertEqual(session_slots(p, "handoff", SLOT, END),
                         ["2026-12-02T02:55:17.123456Z", "2026-12-02T03:55:17.123456Z"])

    def test_private_cli_does_not_authenticate_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "profile.json"
            path.write_text(json.dumps(profile()), encoding="utf-8")
            result = subprocess.run([sys.executable, str(ROOT / "tools/session_preflight.py"), str(path)],
                                    text=True, capture_output=True, check=False)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(json.loads(result.stdout)["decision"], "BLOCKED")
            self.assertNotIn("fixture-chat", result.stdout)
            path.write_text('{"schema_version":1,"schema_version":1}', encoding="utf-8")
            result = subprocess.run([sys.executable, str(ROOT / "tools/session_preflight.py"), str(path)],
                                    text=True, capture_output=True, check=False)
            self.assertEqual(result.returncode, 2)

class SessionObservations(unittest.TestCase):
    def reconcile(self, rows, **kwargs):
        return reconcile_session(profile(), rows, **(dict(role="development", start=SLOT,
            end=END, now="2026-12-02T05:00:00Z", source_verified=True) | kwargs))

    def test_microseconds_and_offsets(self):
        x = normalize_session_observation(profile(), event(), source_verified=True)
        self.assertEqual(x["completed_at"], "2026-12-02T02:41:11.570861Z")
        self.assertEqual(host_timestamp("2026-12-01T21:41:11.570861-05:00"),
                         host_timestamp(x["completed_at"]))
        for invalid in ("2026-12-02T02:42:17", "2026-12-02T02:42:17.1234567Z",
                        "2026-12-02T02:42:17-00:00", "2026-12-02T02:42:17+24:00"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                host_timestamp(invalid)

    def test_early_execution_not_engineering_success(self):
        rows = self.reconcile([event()])
        self.assertEqual(rows[0]["scheduler_status"], "COMPLETED")
        self.assertEqual(rows[0]["timing"], "EARLY")
        self.assertEqual(rows[0]["engineering_status"], "UNVERIFIED")
        self.assertEqual(rows[0]["delivery_status"], "UNKNOWN")
        self.assertEqual(rows[1]["scheduler_status"], "UNKNOWN")

    def test_failed_no_update_and_pending(self):
        for status in ("failed", "no_update"):
            with self.subTest(status=status):
                self.assertEqual(self.reconcile([event(recorded_status=status)])[0]["scheduler_status"],
                                 status.upper())
        self.assertEqual(self.reconcile([], history_complete=True,
                                        now="2026-12-02T02:42:16Z")[0]["scheduler_status"], "PENDING")
        self.assertEqual(self.reconcile([], history_complete=True)[0]["scheduler_status"], "NOT OBSERVED")

    def test_unverified_source_cannot_create_observation(self):
        with self.assertRaises(ValueError):
            normalize_session_observation(profile(), event())
        self.assertEqual(self.reconcile([event()], source_verified=False,
                                        history_complete=True)[0]["scheduler_status"], "UNKNOWN")

    def test_duplicate_attempt_and_conflict(self):
        e = event()
        self.assertEqual(self.reconcile([e, copy.deepcopy(e)])[0]["attempts"], 1)
        self.assertEqual(self.reconcile([e, event(attempt=2)])[0]["scheduler_status"], "MULTIPLE OBSERVED")
        with self.assertRaises(ValueError):
            self.reconcile([e, event(recorded_status="failed")])

    def test_stale_and_out_of_order(self):
        early = event(sequence=1, recorded_status="in_progress", completed_at=None,
                      observed_at="2026-12-02T02:40:24Z")
        late = event(sequence=2)
        self.assertEqual(self.reconcile([late, early])[0]["scheduler_status"], "COMPLETED")
        with self.assertRaises(ValueError):
            self.reconcile([early | {"observed_at": "2026-12-02T02:43:00Z"}, late])
        with self.assertRaises(ValueError):
            self.reconcile([late, event(sequence=3, recorded_status="failed")])

    def test_out_of_slot_and_cross_slot_replay(self):
        with self.assertRaises(ValueError):
            self.reconcile([event(scheduled_at="2026-12-02T02:42:00Z")])
        with self.assertRaises(ValueError):
            self.reconcile([event(), event(scheduled_at="2026-12-02T03:42:17Z", attempt=2)])

    def test_scope_interval_and_future_observation(self):
        for change in ({"repository_id": 456}, {"session_id": "other"}, {"attempt": True},
                       {"recorded_status": "completed", "completed_at": None},
                       {"started_at": "2026-12-02T02:43:00Z"},
                       {"observed_at": "2026-12-02T05:00:01Z"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.reconcile([event(**change)])

    def test_overlapping_roles_are_distinct_observations(self):
        e = event()
        other = event(role="audit")
        self.assertEqual(self.reconcile([e, other])[0]["attempts"], 1)
        self.assertEqual(self.reconcile([e, other], role="audit")[0]["scheduler_status"], "COMPLETED")

if __name__ == "__main__":
    unittest.main()
