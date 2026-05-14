# Tayuya — Phase 2 metrics & evaluation protocol

This document locks **surrogate ASR targets**, **Word Error Rate (WER)** procedure, **human-intelligibility** protocol, and **success criteria** for later phases. Any change here should be treated as a **versioned protocol revision** (note the date in commit messages).

---

## 1. Surrogate ASR priorities

| Priority | Backend | Role in Tayuya |
|----------|---------|----------------|
| **P0** | OpenAI **Whisper** (local, `openai-whisper` package) | Default **surrogate** for optimization and reporting: reproducible on consumer hardware, close to production speech stacks. |
| **P1 (stretch)** | **wav2vec 2.0** / Wav2Vec2 ASR | Transfer / robustness checks against a different inductive bias. |
| **P2 (stretch)** | **USM / Conformer-class** cloud or open weights | Optional; often less convenient for a fixed open-source bench. |

**Phase 2–4 default:** report **Whisper** WER unless explicitly labeled otherwise.

---

## 2. Whisper runtime pins (reporting)

For every published WER number, record (the baseline CLI prints JSON including these fields):

- **`openai-whisper` version** (Python package).
- **`torch` version** and **CPU vs CUDA** (device).
- **Model size** string: one of `tiny`, `base`, `small`, `medium`, `large`, `large-v2`, `large-v3`, etc. **Default for Tayuya reports:** `base` (balance of speed vs quality). **Fast iteration:** `tiny` is allowed but must be labeled `model=tiny` in results tables.
- **Audio path** (or dataset id + utterance id) and **sample rate after loading** (Whisper resamples to **16 kHz** mono internally via `whisper.load_audio`).

Decoding options are fixed in code (`tayuya.evaluation.protocol`) so runs are comparable; do not change them silently between “before/after” rows.

---

## 3. WER definition (orthographic, word-level)

- **Reference:** provided **ground-truth transcript** for the utterance (single string; no timestamps required for Phase 2).
- **Hypothesis:** **full** Whisper `transcribe()` text for that utterance (no manual segmentation).
- **Metric:** **Word Error Rate** via `jiwer.process_words(...).wer` on the **normalized** single-line transcripts (implementation: `tayuya.evaluation.metrics`). Note: jiwer permits WER > 1 when insertions dominate the numerator relative to reference length — this is intentional for asymmetric-length comparisons.

### Text normalization (required)

Applied to both strings before word alignment:

1. NFKC Unicode normalization.
2. Lowercase.
3. Strip leading/trailing whitespace; collapse internal runs of whitespace to a single space.
4. Remove punctuation characters (Unicode category `P*` plus common symbols; see code for exact set).
5. Empty string after normalization → treat as one empty token for `jiwer` (avoid divide-by-zero; see code).

**Rationale:** ASR outputs rarely match punctuation/casing; normalization isolates **word content** errors.

### Not in scope for Phase 2 WER

- Character Error Rate (CER) — optional future column.
- Speaker-dependent calibration, dictionary constraints, or custom lexicons unless added in a future protocol revision.

---

## 4. Whisper decoding protocol (frozen in code)

The evaluation harness calls Whisper with fixed parameters (see `tayuya.evaluation.protocol`):

- **Language:** `en` (forced; avoids detector drift between machines).
- **Task:** transcribe speech to text (`transcribe` API defaults as exposed by pinned `openai-whisper`; temperature and timestamp options set in protocol for reproducibility).

**Greedy vs beam:** The harness sets options intended to match **`temperature=0.0`** and a **fixed, documented** decoding configuration. Whisper’s Python API evolves; **the source of truth is `protocol.py`**, not this prose. When upgrading `openai-whisper`, re-run a **clean-audio sanity** clip and note the version bump in experiments.

---

## 5. Datasets / clips for benchmarking

Phase 2 does **not** require checking in large corpora.

- **Recommended:** LibriSpeech **test-clean** (or a small deterministic subset) — download via official mirrors; cite OpenSLR in publications.
- **Acceptable:** Any **English** WAV/FLAC you have rights to use, paired with an honest reference transcript.
- **Anti-pattern:** Measuring success only on Whisper **training** excerpts used to craft the perturbation (overfitting); hold out disjoint speakers/utterances for reporting.

Dataset rows in results tables should identify **speaker/utterance** when possible.

---

## 6. Human intelligibility protocol (listening)

Full **Mean Opinion Score (MOS)** labs are costly; Tayuya Phase 2 allows a **lighter** ladder:

| Level | Method | Notes |
|-------|--------|-------|
| **L0 (minimum)** | **ABX or MUSHRA-style** pairwise preference on headphones: “Which sounds closer to natural speech?” (**clean** vs **perturbed**). | Fast sanity; not a MOS. |
| **L1** | **5-point Likert** scale: “How intelligible / natural?” per clip, multiple listeners, mean ± CI. | Good OSS default before formal MOS. |
| **L2** | **MOS** (ITU‑T P.800 style) | When you need numbers comparable to telephony/audio papers. |

**Initial project target (from `plan.txt` spirit):** pursue **WER gains** vs Whisper while intelligibility stays **≥ 4.0** on **MOS** *when/if* L2 is run; until then record **Likert ≥ 4** as a provisional bar on L1 with `n≥5` listeners where feasible.

Listening tests MUST use **the same headphone chain** across conditions and **volume-matched** clips (perceived loudness normalization — document procedure when you formalize clips).

---

## 7. Success criteria (engineering)

Interpretation is **paired** experiments on the **same** utterances:

- **Attack success (ASR-side):** **WER** on perturbed audio is **much higher** than baseline on clean audio — e.g. **>85% absolute WER** on Whisper-`base` for a curated test list is a plausible **stretch** headline to aim for once Phase 3+ exists; Phase 2 only establishes **baseline** without perturbation.
- **Human-side:** Intelligibility (L1/L2 above) stays above agreed threshold while ASR collapses — exact numbers are empirical; revise after first EOT codec passes.

Until perturbations exist: Phase 2 **exit** is **documented baseline WER** on at least **one fixed clip** recorded in-repo as a Markdown/JSON appendix or PR description (machine + Whisper version pinned).

---

## 8. Baseline artifact (recommended)

After running:

```bash
python -m pip install -e ".[eval]"
python -m tayuya.evaluation baseline --wav /path/to/clip.wav --reference "verbatim reference text" --model base \
  --json-out docs/baseline_runs/sample_machine.json
```

(`--json-out` opens the path for writing; create `docs/baseline_runs/` first.)

Commit **redacted** paths if needed; keep **hypothesis**, **WER**, **`openai-whisper` version**, **`torch` version**, **`model`**.

---

## 9. Ethics reminder

Publishing WER deltas is research communication. Do not present results as guarantees against **commercial** transcription without naming **exact** stack and stressing **Responsible use** (`README.md`).
