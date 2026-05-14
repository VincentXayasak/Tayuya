"""Text normalization + WER helpers."""

from __future__ import annotations

import re
import unicodedata

import jiwer


def normalize_transcript(text: str) -> str:
    """Protocol in docs/metrics_spec.md §3 — keep in sync."""

    normalized = unicodedata.normalize("NFKC", text)
    normalized = normalized.strip().lower()
    normalized = re.sub(r"\s+", " ", normalized)
    normalized = "".join(ch for ch in normalized if unicodedata.category(ch) != "Po")
    punctuation_extra = "".join(['!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~”“‘’‚‛†‡•…‰′″‹›※'])
    remove_set = set(punctuation_extra)
    normalized = "".join(ch for ch in normalized if ch not in remove_set)
    return normalized.strip()


def normalized_wer(reference: str, hypothesis: str) -> float:
    """Word error rate after shared normalization."""

    reference_joined = " ".join(normalize_transcript(reference).split())
    hypothesis_joined = " ".join(normalize_transcript(hypothesis).split())
    return float(jiwer.process_words(reference_joined, hypothesis_joined).wer)
