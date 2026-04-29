from __future__ import annotations

import pandas as pd


def detect_regime_shift(df: pd.DataFrame, col: str, window: int = 2) -> pd.Series:
    rolling = df[col].rolling(window).mean()
    return rolling.diff().abs() > rolling.diff().std()
