# Tayuya

Tayuya is an **open-source** research project: a software DSP path that processes a live microphone stream before it reaches meeting or recording apps. The long-term goal (see `plan.txt`) is to study **adversarial / universal perturbations** that raise **Word Error Rate (WER)** for dominant **Transformer ASR** systems while keeping speech **intelligible to humans**.

**Current status:** Phase 2 — metrics protocol + baseline Whisper WER CLI (offline, clean audio only). Realtime DSP and adversarial training are **not** implemented yet.

## What Tayuya is *not*

- Not a recommendation to circumvent laws, workplace policies, or terms of service of any platform or service.
- Not a substitute for obtaining **consent** before recording or transcribing conversations.
- Not guaranteed to bypass specific products; cloud ASR evolves and may differ from local baselines.

## Responsible use & accessibility

- Disrupting captions or transcripts can harm **accessibility** (Deaf/HoH users, live captions).
- Automated recording, wiretapping, or hidden recording may be **illegal** in your jurisdiction; this project does not provide legal advice.
- Use only in environments where all parties understand how audio is processed and **consent** to it.

## Requirements

- **Python 3.11+** (see `.python-version` for the team’s pinned line)

## Install (from source)

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
python -m pip install -U pip
python -m pip install -e .
```

JiWER is bundled for text/WER tooling. **Whisper-based baselines** need the `[eval]` extra (pulls PyTorch):

```bash
python -m pip install -e ".[eval]"
```

## Documentation

- **Metrics protocol (WER, Whisper pins, listening-study ladder):** [`docs/metrics_spec.md`](docs/metrics_spec.md)

## Baseline WER (no perturbation yet)

Requires `.[eval]` and a short WAV + matching reference transcript (see [`testdata/README.md`](testdata/README.md)):

```bash
python -m tayuya.evaluation baseline --wav /path/to/clip.wav --reference "verbatim reference text" --model base
```

Write a JSON artifact (for commits or appendix tables):

```bash
python -m tayuya.evaluation baseline --wav /path/to/clip.wav \
  --reference-file ./reference.txt --model base --json-out docs/baseline_runs/my_machine.json
```

## Tests

```bash
python -m pip install -e ".[dev]"
pytest -q
```

## Sanity check

```bash
python scripts/sanity_check.py
```

You should see `ok 0.1.0`. If import fails, ensure you ran `pip install -e .` from the repo root.

## Roadmap

Phased plan: `plan.txt`

## License

MIT — see `LICENSE`.
