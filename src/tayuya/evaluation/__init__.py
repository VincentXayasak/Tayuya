"""Baseline ASR benchmarks and WER tools (Phase 2)."""

from tayuya.evaluation.metrics import normalized_wer
from tayuya.evaluation.protocol import DEFAULT_WHISPER_MODEL

__all__ = ["DEFAULT_WHISPER_MODEL", "normalized_wer"]
