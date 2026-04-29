from __future__ import annotations

from pathlib import Path

import pandas as pd
import yaml

from src.scraper.ir_scraper import OntoIRScraper
from src.quant.signal_engine import build_signals


def main() -> None:
    root = Path(__file__).parent
    cfg = yaml.safe_load((root / "config.yaml").read_text())

    scraper = OntoIRScraper(
        base_url=cfg["company"]["ir_events_url"],
        raw_html_dir=root / cfg["paths"]["raw_html"],
        user_agent=cfg["scraper"]["user_agent"],
        timeout=cfg["scraper"]["timeout_seconds"],
    )
    events_path = root / cfg["paths"]["processed"] / "events.json"
    events = scraper.run(events_path)

    rows = []
    for e in events:
        rows.append(
            {
                "date": e.date or "1970-01-01",
                "revenue_tone": 0.0,
                "growth_confidence": 0.0,
                "uncertainty": 0.0,
                "ai_exposure": 0.0,
                "sentiment_score": 0.0,
            }
        )

    signals = build_signals(rows) if rows else pd.DataFrame(columns=["date", "revenue_tone", "growth_confidence", "uncertainty", "ai_exposure", "sentiment_score"])
    out = root / cfg["paths"]["processed"] / "signals.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    signals.to_csv(out, index=False)


if __name__ == "__main__":
    main()
