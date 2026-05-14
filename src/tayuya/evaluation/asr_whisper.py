"""OpenAI Whisper ASR wrapper for fixed-protocol evaluation."""

from __future__ import annotations

import importlib.metadata
from typing import Any

import whisper

from tayuya.evaluation.protocol import transcribe_options_for_device


def dependency_versions() -> dict[str, str]:
    return {
        "openai-whisper": importlib.metadata.version("openai-whisper"),
        "torch": importlib.metadata.version("torch"),
    }


def transcribe_path(
    audio_path: str,
    model_size: str,
    *,
    device: str | None = None,
) -> tuple[str, dict[str, Any]]:
    """Transcribe a file path; Whisper loads audio as 16 kHz mono float32."""

    model = whisper.load_model(model_size, device=device)
    audio = whisper.load_audio(audio_path)
    opts = transcribe_options_for_device(model.device.type)
    result = model.transcribe(audio, **opts)
    meta = {
        **dependency_versions(),
        "model_size": model_size,
        "device": str(model.device),
        "whisper_language": result.get("language"),
    }
    hypothesis = (result.get("text") or "").strip()
    return hypothesis, meta
