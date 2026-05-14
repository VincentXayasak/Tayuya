"""Baseline WER: clean audio through Whisper vs reference transcript."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from tayuya.evaluation.asr_whisper import transcribe_path
from tayuya.evaluation.metrics import normalized_wer


@dataclass(frozen=True)
class BaselineResult:
    """Artifact for reproducibility."""

    wer: float
    reference_text: str
    hypothesis_text: str
    openai_whisper_version: str
    torch_version: str
    model_size: str
    device: str
    whisper_language: str | None
    wav_path: str

    def to_json_dict(self) -> dict[str, float | str | None]:
        return asdict(self)


def run_baseline(
    wav_path: str,
    reference_text: str,
    *,
    model_size: str,
    device: str | None = None,
) -> BaselineResult:
    hypothesis_text, meta = transcribe_path(wav_path, model_size, device=device)
    wer = normalized_wer(reference_text, hypothesis_text)
    return BaselineResult(
        wer=wer,
        reference_text=reference_text,
        hypothesis_text=hypothesis_text,
        openai_whisper_version=str(meta["openai-whisper"]),
        torch_version=str(meta["torch"]),
        model_size=str(meta.get("model_size", model_size)),
        device=str(meta.get("device", "")),
        whisper_language=meta.get("whisper_language"),
        wav_path=wav_path,
    )
