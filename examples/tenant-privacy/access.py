"""Authorize synthetic tenant reads and emit a minimal audit event."""


class TenantStore:
    def __init__(self):
        self.records = {
            "east": {"east-1": "synthetic east secret"},
            "west": {"west-1": "synthetic west secret"},
        }
        self.audit = []

    def read(self, actor_tenant, target_tenant, record_id):
        allowed = actor_tenant == target_tenant and record_id in self.records.get(
            target_tenant, {}
        )
        outcome = "allowed" if allowed else "denied"
        self.audit.append(
            {
                "actor_tenant": actor_tenant,
                "target_tenant": target_tenant,
                "record_id": record_id,
                "outcome": outcome,
            }
        )
        return self.records[target_tenant][record_id] if allowed else None
