from __future__ import annotations

POSITIVE = {"strong", "improving", "growth", "confident", "momentum", "record"}
NEGATIVE = {"weak", "pressure", "uncertain", "volatile", "cautious", "headwind"}


def simple_sentiment_score(text: str) -> float:
    words = text.lower().split()
    if not words:
        return 0.0
    pos = sum(1 for w in words if w in POSITIVE)
    neg = sum(1 for w in words if w in NEGATIVE)
    return (pos - neg) / len(words)
