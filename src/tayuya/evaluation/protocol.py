"""Frozen evaluation knobs — versioning lives here."""

from __future__ import annotations

from typing import Any

# Reporting default; override via CLI (--model).
DEFAULT_WHISPER_MODEL = "base"


# Passed into `Whisper.transcribe` as documented in `decode_options`; `fp16` is set per-device.
TRANSCRIBE_KWARGS_COMMON: dict[str, Any] = {
    # Scalar temperature disables the default multi-step fallback ladder in openai-whisper.
    "temperature": 0.0,
    "verbose": False,
    "word_timestamps": False,
    # Force English decoding without running language detection on multilingual checkpoints.
    "language": "en",
    "task": "transcribe",
}


def transcribe_options_for_device(device_type: str) -> dict[str, Any]:
    """Decode kwargs merged by `whisper.transcribe`; fp16 tracks CUDA."""

    opts = dict(TRANSCRIBE_KWARGS_COMMON)
    opts["fp16"] = device_type == "cuda"
    return opts
