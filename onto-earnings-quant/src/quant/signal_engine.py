from __future__ import annotations

import pandas as pd


def build_signals(rows: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(rows).sort_values("date")
    df["sentiment_delta"] = df["sentiment_score"].diff()
    df["tone_momentum"] = df["revenue_tone"].rolling(2).mean()
    return df
