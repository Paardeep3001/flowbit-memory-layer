import time
from typing import List, Dict, Any


def add_audit(audit: List[Dict[str, Any]], step: str, details: str):
    audit.append({"step": step, "timestamp": time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), "details": details})
