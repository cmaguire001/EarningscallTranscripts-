from __future__ import annotations


def keyword_counts(text: str, keywords: list[str]) -> dict[str, int]:
    lowered = text.lower()
    return {kw: lowered.count(kw.lower()) for kw in keywords}
