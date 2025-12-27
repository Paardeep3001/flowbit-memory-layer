from typing import Dict, Any


def decide(normalized: Dict[str, Any], proposed: list, memories_confidence: float) -> Dict[str, Any]:
    # Simple decision logic using confidence thresholds
    threshold_auto = 0.8
    threshold_suggest = 0.5
    result = {"requiresHumanReview": True, "reasoning": "", "confidenceScore": 0.0}

    # compute a simple score
    score = memories_confidence
    if score >= threshold_auto and len(proposed) > 0:
        result["requiresHumanReview"] = False
        result["reasoning"] = "High-confidence memories applied; auto-accepting corrections."
    elif score >= threshold_suggest:
        result["requiresHumanReview"] = True
        result["reasoning"] = "Memories applied with medium confidence; suggesting corrections for review."
    else:
        result["requiresHumanReview"] = True
        result["reasoning"] = "Low-confidence or no memories found; escalate for human review."

    result["confidenceScore"] = round(score, 3)
    return result
