from __future__ import annotations

import re
from datetime import datetime


def extract_quarter_label(title: str, event_date: str | None = None) -> str:
    match = re.search(r"Q([1-4])\s*(20\d{2})", title, flags=re.IGNORECASE)
    if match:
        return f"{match.group(2)}_Q{match.group(1)}"
    if event_date:
        dt = datetime.fromisoformat(event_date)
        quarter = (dt.month - 1) // 3 + 1
        return f"{dt.year}_Q{quarter}"
    return "unknown_quarter"
