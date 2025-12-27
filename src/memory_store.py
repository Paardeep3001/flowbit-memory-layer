import time
from typing import Dict, Any, List


class MemoryEntry:
    def __init__(self, key: str, value: Any, confidence: float = 0.6, source: str = "system"):
        self.key = key
        self.value = value
        self.confidence = confidence
        self.count = 1
        self.first_seen = time.time()
        self.last_seen = self.first_seen
        self.source = source

    def reinforce(self, amount: float = 0.1):
        self.count += 1
        self.confidence = min(0.999, self.confidence + amount)
        self.last_seen = time.time()

    def weaken(self, amount: float = 0.1):
        self.confidence = max(0.0, self.confidence - amount)
        self.last_seen = time.time()


class MemoryStore:
    """Simple in-memory store for vendor, correction and resolution memories."""

    def __init__(self):
        self.vendor_mem: Dict[str, Dict[str, MemoryEntry]] = {}
        self.correction_mem: Dict[str, Dict[str, MemoryEntry]] = {}
        self.resolution_mem: Dict[str, Dict[str, MemoryEntry]] = {}

    def _get_bucket(self, bucket: Dict[str, Dict[str, MemoryEntry]], vendor: str):
        if vendor not in bucket:
            bucket[vendor] = {}
        return bucket[vendor]

    def add_vendor_memory(self, vendor: str, key: str, value: Any, confidence: float = 0.6):
        b = self._get_bucket(self.vendor_mem, vendor)
        if key in b:
            b[key].reinforce()
        else:
            b[key] = MemoryEntry(key, value, confidence, source="vendor")

    def get_vendor_memories(self, vendor: str) -> List[MemoryEntry]:
        return list(self.vendor_mem.get(vendor, {}).values())

    def add_correction_memory(self, vendor: str, pattern: str, correction: Any, confidence: float = 0.6):
        b = self._get_bucket(self.correction_mem, vendor)
        if pattern in b:
            b[pattern].reinforce()
        else:
            b[pattern] = MemoryEntry(pattern, correction, confidence, source="correction")

    def get_correction_memories(self, vendor: str) -> List[MemoryEntry]:
        return list(self.correction_mem.get(vendor, {}).values())

    def add_resolution(self, vendor: str, issue_key: str, resolution: str, confidence: float = 0.6):
        b = self._get_bucket(self.resolution_mem, vendor)
        if issue_key in b:
            b[issue_key].reinforce()
        else:
            b[issue_key] = MemoryEntry(issue_key, resolution, confidence, source="resolution")

    def get_resolutions(self, vendor: str) -> List[MemoryEntry]:
        return list(self.resolution_mem.get(vendor, {}).values())
