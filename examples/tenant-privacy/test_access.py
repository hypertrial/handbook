import json
import unittest

from access import TenantStore


class SharedTenantStore(TenantStore):
    def read(self, actor_tenant, target_tenant, record_id):
        return super().read(target_tenant, target_tenant, record_id)


class PayloadAuditStore(TenantStore):
    def read(self, actor_tenant, target_tenant, record_id):
        result = super().read(actor_tenant, target_tenant, record_id)
        self.audit[-1]["payload"] = self.records[target_tenant][record_id]
        return result


class WrongAuditActorStore(TenantStore):
    def read(self, actor_tenant, target_tenant, record_id):
        result = super().read(actor_tenant, target_tenant, record_id)
        self.audit[-1]["actor_tenant"] = "incorrect"
        return result


class TenantAccessTests(unittest.TestCase):
    def check_access(self, store_type):
        store = store_type()
        self.assertEqual(store.read("east", "east", "east-1"), "synthetic east secret")
        self.assertEqual(store.read("west", "west", "west-1"), "synthetic west secret")
        self.assertIsNone(store.read("east", "west", "west-1"))
        self.assertIsNone(store.read("west", "east", "east-1"))
        self.assertEqual(
            store.audit,
            [
                {
                    "actor_tenant": "east",
                    "target_tenant": "east",
                    "record_id": "east-1",
                    "outcome": "allowed",
                },
                {
                    "actor_tenant": "west",
                    "target_tenant": "west",
                    "record_id": "west-1",
                    "outcome": "allowed",
                },
                {
                    "actor_tenant": "east",
                    "target_tenant": "west",
                    "record_id": "west-1",
                    "outcome": "denied",
                },
                {
                    "actor_tenant": "west",
                    "target_tenant": "east",
                    "record_id": "east-1",
                    "outcome": "denied",
                },
            ],
        )
        encoded_audit = json.dumps(store.audit)
        self.assertNotIn("synthetic east secret", encoded_audit)
        self.assertNotIn("synthetic west secret", encoded_audit)

    def test_owned_and_cross_tenant_reads_and_audit(self):
        self.check_access(TenantStore)

    def test_absent_record_is_denied_without_payload(self):
        store = TenantStore()
        self.assertIsNone(store.read("east", "east", "missing"))
        self.assertEqual(store.audit[-1]["outcome"], "denied")
        self.assertNotIn("payload", store.audit[-1])

    def test_cross_tenant_fault_is_detected_by_same_oracle(self):
        with self.assertRaises(AssertionError):
            self.check_access(SharedTenantStore)

    def test_audit_payload_fault_is_detected_by_same_oracle(self):
        with self.assertRaises(AssertionError):
            self.check_access(PayloadAuditStore)

    def test_wrong_audit_actor_is_detected_by_same_oracle(self):
        with self.assertRaises(AssertionError):
            self.check_access(WrongAuditActorStore)


if __name__ == "__main__":
    unittest.main()
