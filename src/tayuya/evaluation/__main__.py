"""CLI entry: python -m tayuya.evaluation baseline ..."""

from __future__ import annotations

import argparse
import json
import sys

from tayuya.evaluation.protocol import DEFAULT_WHISPER_MODEL


def _read_reference(reference: str | None, reference_file: str | None) -> str:
    if reference is not None:
        return reference
    assert reference_file is not None
    if reference_file == "-":
        return sys.stdin.read()
    with open(reference_file, encoding="utf-8") as f:
        return f.read()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m tayuya.evaluation")
    sub = parser.add_subparsers(dest="cmd", required=True)

    baseline = sub.add_parser("baseline", help="WER on clean WAV vs Whisper (no perturbation)")
    baseline.add_argument("--wav", required=True, help="Path to audio readable by whisper.load_audio")
    g = baseline.add_mutually_exclusive_group(required=True)
    g.add_argument("--reference", default=None, help="Ground-truth transcript")
    g.add_argument("--reference-file", dest="reference_file", default=None, help="UTF-8 file; use '-' for stdin")

    baseline.add_argument("--model", default=DEFAULT_WHISPER_MODEL, help="Whisper id (tiny, base, ...)")
    baseline.add_argument("--device", default=None, help="Device hint for whisper.load_model (e.g. cuda, cpu)")
    baseline.add_argument("--json-out", dest="json_out", default=None, help="Write BaselineResult JSON")

    ns = parser.parse_args(argv)

    if ns.cmd != "baseline":
        parser.print_help(file=sys.stderr)
        return 2

    reference_text = _read_reference(ns.reference, ns.reference_file).strip()

    try:
        from tayuya.evaluation.baseline import run_baseline
    except ImportError as e:
        print(
            "Whisper inference requires optional extras:\n"
            '  python -m pip install -e ".[eval]"\n'
            f"Import error: {e}",
            file=sys.stderr,
        )
        return 1

    report = run_baseline(ns.wav, reference_text, model_size=ns.model, device=ns.device)

    print(f"wer={report.wer:.6f}")
    print(f"hypothesis={report.hypothesis_text!r}")
    print(f"reference={report.reference_text!r}")
    print(f"model={report.model_size} device={report.device}")
    print(f"openai-whisper={report.openai_whisper_version} torch={report.torch_version}")

    if ns.json_out:
        with open(ns.json_out, "w", encoding="utf-8") as f:
            json.dump(report.to_json_dict(), f, indent=2)
            f.write("\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
