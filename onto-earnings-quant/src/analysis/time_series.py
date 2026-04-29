from __future__ import annotations

import pandas as pd


def quarter_over_quarter(df: pd.DataFrame, col: str) -> pd.Series:
    return df[col].pct_change()
