from __future__ import annotations

import pandas as pd


def zscore_anomalies(series: pd.Series, threshold: float = 2.0) -> pd.Series:
    z = (series - series.mean()) / (series.std() or 1.0)
    return z.abs() >= threshold
