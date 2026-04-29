from __future__ import annotations


def ecni(growth_confidence: float, ai_exposure: float, uncertainty: float) -> float:
    return 0.45 * growth_confidence + 0.35 * ai_exposure - 0.20 * uncertainty
