# Baseline JSON artifacts

Store machine-readable Whisper baseline runs here (optional to commit):

- Prefer **excluding** proprietary audio paths — redact filenames if needed while keeping Whisper/torch/model fields.
- One JSON blob per invocation is written by `--json-out` on `python -m tayuya.evaluation baseline`.

This directory can stay empty until you capture your first public baseline.
