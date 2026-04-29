from __future__ import annotations

import pandas as pd


def compare_latest_vs_prior(df: pd.DataFrame, col: str) -> float:
    if len(df) < 2:
        return 0.0
    return float(df[col].iloc[-1] - df[col].iloc[-2])
