import math
import time


def decay(confidence: float, last_seen: float, now: float = None) -> float:
    """Time-based decay: small exponential decay per day."""
    now = now or time.time()
    days = max(0.0, (now - last_seen) / (60 * 60 * 24))
    # half-life of 90 days
    half_life = 90.0
    decayed = confidence * (0.5 ** (days / half_life))
    return float(max(0.0, min(0.999, decayed)))


def combine(confidences):
    if not confidences:
        return 0.0
    # simple weighted average
    return float(sum(confidences) / len(confidences))
