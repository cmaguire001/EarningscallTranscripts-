from __future__ import annotations

from pathlib import Path

from faster_whisper import WhisperModel


def transcribe_audio(audio_path: Path, transcript_path: Path, model_size: str = "small") -> Path:
    transcript_path.parent.mkdir(parents=True, exist_ok=True)
    if transcript_path.exists():
        return transcript_path

    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(str(audio_path), beam_size=5, vad_filter=True)

    with transcript_path.open("w", encoding="utf-8") as f:
        for seg in segments:
            speaker = "Speaker"
            f.write(f"[{seg.start:8.2f}-{seg.end:8.2f}] {speaker}: {seg.text.strip()}\n")
    return transcript_path
