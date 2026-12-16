"""Identity and authorization are supplied inputs (contract 16, interpretation Q-1). A caller that leaves them
out must be denied: identity defaults to MISSING and permission to False in every entry point that takes them.
Each test omits the input on purpose. Deterministic and offline; software evidence only."""
import copy
import dataclasses
import inspect
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests" / "lifecycle"))
import lifecycle_support as S  # noqa: E402
from kritva_motion import admission as ad  # noqa: E402
from kritva_motion.lifecycle import LifecycleEngine  # noqa: E402
from kritva_motion.lifecycle import engine as engine_module  # noqa: E402
from kritva_motion.stores import CommandHistory, ConfigurationRegistry, Coordinator, IdempotencyStore  # noqa: E402

A = "client-A"


def defaults(cls):
    return {f.name: f.default for f in dataclasses.fields(cls) if f.name in ("identity", "permission_granted")}


def context_without_authorization():
    """The context of a valid command with identity and permission left out."""
    c = S.base.ctx()
    kw = {f.name: getattr(c, f.name) for f in dataclasses.fields(c) if f.name not in ("identity", "permission_granted")}
    return kw


class TestAdmissionDefaults(unittest.TestCase):
    def test_context_defaults_deny(self):
        self.assertEqual(defaults(ad.AdmissionContext), {"identity": "MISSING", "permission_granted": False})
        self.assertEqual(defaults(ad.QueryContext), {"identity": "MISSING", "permission_granted": False})

    def test_a_command_without_identity_is_unauthenticated(self):
        r = ad.admit(ad.AdmissionContext(**context_without_authorization()))
        self.assertEqual((r.accepted, r.code, r.step), (False, "UNAUTHENTICATED", 1))

    def test_a_command_without_permission_is_denied(self):
        r = ad.admit(ad.AdmissionContext(identity="VALID", **context_without_authorization()))
        self.assertEqual((r.accepted, r.code, r.step), (False, "PERMISSION_DENIED", 3))

    def test_a_query_without_identity_or_permission_is_refused(self):
        q = dict(query_type="GET_JOINT_STATE", argument="joint-1", active_config=copy.deepcopy(S.base.CONFIG))
        self.assertEqual(ad.admit_query(ad.QueryContext(**q)).code, "UNAUTHENTICATED")
        self.assertEqual(ad.admit_query(ad.QueryContext(identity="VALID", **q)).code, "PERMISSION_DENIED")


class TestEngineDefaults(unittest.TestCase):
    def test_submit_and_command_record_defaults_deny(self):
        params = inspect.signature(LifecycleEngine.submit).parameters
        self.assertEqual((params["identity"].default, params["permission_granted"].default), ("MISSING", False))
        self.assertEqual(defaults(engine_module._Command), {"identity": "MISSING", "permission_granted": False})

    def test_submit_without_identity_or_permission_creates_no_command(self):
        e = S.engine()
        S.ready(e)
        r = e.submit(S.pos_cmd(0.5), 10)
        self.assertEqual((r.admission.accepted, r.admission.code), (False, "UNAUTHENTICATED"))
        r = e.submit(S.pos_cmd(0.5), 11, identity="VALID")
        self.assertEqual((r.admission.accepted, r.admission.code), (False, "PERMISSION_DENIED"))
        self.assertEqual(e.commands(), [])


class TestStoreDefaults(unittest.TestCase):
    def test_coordinator_rejects_and_records_the_denied_outcome(self):
        e = LifecycleEngine(None, copy.deepcopy(S.base.BACKEND), None)
        store, hist = IdempotencyStore(20000), CommandHistory(100000)
        ConfigurationRegistry(e, S.base.CAPS, store).activate(copy.deepcopy(S.base.CONFIG), 0, permission_granted=True)
        S.ready(e)
        co = Coordinator(e, store, hist)
        r = co.submit(A, S.pos_cmd(0.5), 10, "2026-12-15T00:00:10Z")
        self.assertEqual((r.admission.accepted, r.admission.code), (False, "UNAUTHENTICATED"))
        self.assertEqual([h["authorization_outcome"] for h in hist.read()],
                         [{"identity": "MISSING", "permission_granted": False}])

    def test_activation_without_permission_is_recorded_as_not_granted(self):
        default = inspect.signature(ConfigurationRegistry.activate).parameters["permission_granted"].default
        self.assertIs(default, False)
        e = LifecycleEngine(None, copy.deepcopy(S.base.BACKEND), None)
        rec = ConfigurationRegistry(e, S.base.CAPS).activate(copy.deepcopy(S.base.CONFIG), 0)
        self.assertEqual(rec["authorization"], {"permission_granted": False})


if __name__ == "__main__":
    unittest.main()
