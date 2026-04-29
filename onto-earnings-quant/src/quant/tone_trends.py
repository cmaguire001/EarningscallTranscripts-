from __future__ import annotations

import pandas as pd


def tone_volatility(series: pd.Series) -> float:
    return float(series.diff().std()) if len(series) > 1 else 0.0
