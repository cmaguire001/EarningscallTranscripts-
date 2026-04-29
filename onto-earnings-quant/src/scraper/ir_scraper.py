from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import Iterable

import requests
from bs4 import BeautifulSoup


@dataclass
class IREvent:
    date: str
    event_type: str
    title: str
    webcast_url: str | None
    audio_url: str | None
    presentation_url: str | None


class OntoIRScraper:
    def __init__(self, base_url: str, raw_html_dir: Path, user_agent: str, timeout: int = 30):
        self.base_url = base_url
        self.raw_html_dir = raw_html_dir
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": user_agent})
        self.raw_html_dir.mkdir(parents=True, exist_ok=True)

    def fetch_html(self, url: str) -> str:
        response = self.session.get(url, timeout=self.timeout)
        response.raise_for_status()
        html = response.text
        stamp = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
        snapshot = self.raw_html_dir / f"events_{stamp}.html"
        snapshot.write_text(html, encoding="utf-8")
        return html

    def parse_events(self, html: str) -> list[IREvent]:
        soup = BeautifulSoup(html, "lxml")
        events: list[IREvent] = []
        cards = soup.select("a[href], li, .module_item")
        for card in cards:
            text = " ".join(card.get_text(" ", strip=True).split())
            if "earnings" not in text.lower():
                continue
            href = card.get("href") if card.name == "a" else None
            title = text[:180]
            events.append(
                IREvent(
                    date="",
                    event_type="earnings_call",
                    title=title,
                    webcast_url=href,
                    audio_url=None,
                    presentation_url=None,
                )
            )
        dedup = {(e.title, e.webcast_url): e for e in events}
        return list(dedup.values())

    def run(self, output_path: Path) -> list[IREvent]:
        html = self.fetch_html(self.base_url)
        events = self.parse_events(html)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps([asdict(e) for e in events], indent=2), encoding="utf-8")
        return events


def load_events(path: Path) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))
