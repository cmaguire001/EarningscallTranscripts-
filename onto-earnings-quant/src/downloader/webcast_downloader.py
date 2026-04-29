from __future__ import annotations

import subprocess
from pathlib import Path


def download_webcast(url: str, output_mp3: Path) -> Path:
    output_mp3.parent.mkdir(parents=True, exist_ok=True)
    if output_mp3.exists():
        return output_mp3

    cmd = [
        "yt-dlp",
        "-x",
        "--audio-format",
        "mp3",
        "-o",
        str(output_mp3.with_suffix(".%(ext)s")),
        url,
    ]
    subprocess.run(cmd, check=True)
    return output_mp3
