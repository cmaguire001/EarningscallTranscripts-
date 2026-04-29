from __future__ import annotations

import plotly.express as px
import pandas as pd


def sentiment_dashboard(df: pd.DataFrame):
    return px.line(df, x="date", y=["sentiment_score", "growth_confidence", "uncertainty"])
