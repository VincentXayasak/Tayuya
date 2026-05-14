# Test audio (optional)

Phase 2 does **not** commit large corpora. For a repeatable **baseline WER**:

1. Take any short **English** clip you may use legally (recommended: LibriSpeech test-clean subsets).
2. Save the reference transcript verbatim (matching the utterance audio).
3. Run:

```bash
python -m pip install -e ".[eval]"
python -m tayuya.evaluation baseline --wav ./your_clip.wav --reference "matching transcript…" \
  --model base --json-out docs/baseline_runs/your_run.json
```

Document hardware + driver where you record headline numbers (`docs/metrics_spec.md`).
