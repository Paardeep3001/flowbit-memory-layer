from typing import Dict, Any, List


def is_duplicate(invoice: Dict[str, Any], seen: List[Dict[str, Any]]) -> bool:
    v = invoice.get("vendor")
    num = invoice.get("invoiceNumber")
    date = invoice.get("date")
    for s in seen:
        if s.get("vendor") == v and s.get("invoiceNumber") == num:
            # close dates check could be added
            return True
    return False
