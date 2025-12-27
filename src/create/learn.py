from typing import Dict, Any
from ..memory_store import MemoryStore
from ..utils.audit import add_audit


def learn(invoice: Dict[str, Any], human_corrections: Dict[str, Any], store: MemoryStore) -> Dict[str, Any]:
    vendor = invoice.get("vendor", "")
    audit = []
    updates = []

    # human_corrections is a mapping of fields corrected by humans
    for k, v in human_corrections.items():
        # example rule: if human changed field name mapping, create vendor memory
        if k == "serviceDate_mapping":
            store.add_vendor_memory(vendor, k, {"maps_from": v.get("from"), "maps_to": v.get("to"), "maps_to_field": v.get("to")}, 0.8)
            updates.append(f"Added vendor mapping {v.get('from')} -> {v.get('to')}")
            add_audit(audit, "learn", f"Added vendor mapping {v.get('from')}->{v.get('to')}")

        # corrections for numeric mismatches
        if k == "corrections":
            for pattern, corr in v.items():
                store.add_correction_memory(vendor, pattern, corr, 0.7)
                updates.append(f"Added correction memory for pattern {pattern}")
                add_audit(audit, "learn", f"Added correction memory {pattern}")

        if k == "resolution":
            for issue, res in v.items():
                store.add_resolution(vendor, issue, res, 0.7)
                updates.append(f"Added resolution memory for {issue}")
                add_audit(audit, "learn", f"Added resolution memory {issue}")

    return {"memoryUpdates": updates, "audit": audit}
