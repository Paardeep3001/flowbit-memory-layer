from typing import Dict, Any, List
from ..memory_store import MemoryStore


def recall(invoice: Dict[str, Any], store: MemoryStore) -> List[Dict[str, Any]]:
    vendor = invoice.get("vendor", "")
    memories = []

    # vendor memories
    for m in store.get_vendor_memories(vendor):
        memories.append({"type": "vendor", "key": m.key, "value": m.value, "confidence": m.confidence})

    # correction memories
    for m in store.get_correction_memories(vendor):
        memories.append({"type": "correction", "pattern": m.key, "correction": m.value, "confidence": m.confidence})

    # resolution memories
    for m in store.get_resolutions(vendor):
        memories.append({"type": "resolution", "issue": m.key, "resolution": m.value, "confidence": m.confidence})

    return memories
