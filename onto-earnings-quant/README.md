# ONTO Earnings Call Quant Research System

Pipeline to scrape ONTO IR events, download webcast audio, transcribe calls, and turn language into quarterly quant signals.

## Quickstart
1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. `python main.py`

## Outputs
- `data/raw_html/`: archived IR HTML snapshots
- `data/audio/`: webcast mp3 files
- `data/transcripts/`: Whisper transcript text files
- `data/processed/events.json`: structured event metadata
- `data/processed/signals.csv`: time-series language factors
- `report.md`: language-only bull/bear investment view

## Extension Design
The code is modular (`scraper`, `downloader`, `transcription`, `nlp`, `quant`, `analysis`) so the same framework can be reused for other semiconductor issuers (TSMC, AMAT, LRCX) by only changing `config.yaml` inputs.
