from typing import Dict, Any, List
from ..utils.audit import add_audit


def apply_memories(invoice: Dict[str, Any], memories: List[Dict[str, Any]]) -> Dict[str, Any]:
    normalized = dict(invoice.get("extracted", {}))
    proposed = []
    audit = []

    for m in memories:
        if m["type"] == "vendor":
            # vendor-level mapping, e.g., map local field names
            key = m["key"]
            val = m["value"]
            if isinstance(val, dict) and "maps_to" in val:
                src_field = val.get("maps_from")
                dst_field = val.get("maps_to")
                if src_field in invoice.get("rawText", "") or src_field in invoice.get("extracted", {}):
                    proposed.append(f"Map {src_field} -> {dst_field} using vendor memory")
                    normalized[dst_field] = invoice.get("extracted", {}).get(dst_field) or invoice.get("extracted", {}).get(src_field) or val.get("example")
                    add_audit(audit, "apply", f"Applied vendor mapping {src_field}->{dst_field}")

        if m["type"] == "correction":
            # apply correction patterns heuristically
            pattern = m.get("pattern")
            corr = m.get("correction")
            if pattern in invoice.get("rawText", "") or pattern in invoice.get("extracted", {}).get("description", ""):
                proposed.append(f"Apply correction for pattern '{pattern}': {corr}")
                normalized.update(corr)
                add_audit(audit, "apply", f"Applied correction for {pattern}")

        if m["type"] == "resolution":
            # surface resolution suggestions
            proposed.append(f"Resolution memory: {m.get('issue')} -> {m.get('resolution')}")
            add_audit(audit, "apply", f"Suggested resolution for {m.get('issue')}")

    return {"normalizedInvoice": normalized, "proposedCorrections": proposed, "audit": audit}
