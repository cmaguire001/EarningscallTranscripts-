from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd


def plot_sentiment(df: pd.DataFrame, out_path: str) -> None:
    plt.figure(figsize=(8, 4))
    plt.plot(df["date"], df["sentiment_score"], marker="o")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(out_path)
