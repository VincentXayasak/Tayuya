from tayuya.evaluation.metrics import normalized_wer, normalize_transcript


def test_normalize_transcript_punctuation_spacing() -> None:
    assert normalize_transcript("  Hello,  World!!  ") == "hello world"


def test_normalized_wer_identical() -> None:
    assert normalized_wer("Hello world.", "hello world!") == 0.0


def test_normalized_wer_substitution() -> None:
    assert normalized_wer("hello world", "hello there") > 0.0


def test_normalized_wer_empty_pairs() -> None:
    assert normalized_wer("", "") == 0.0


def test_normalized_wer_hypothesis_missing() -> None:
    """All reference words absent in hypothesis ⇒ high/zero matches depending on empties."""

    assert normalized_wer("only reference", "") == 1.0


def test_normalized_wer_hypothesis_noise() -> None:
    """Extra junk in hypothesis ⇒ non-zero."""

    wer = normalized_wer("say this", "say this oh and also that")
    assert wer > 0.0


def test_normalized_wer_scale() -> None:
    """Worst plausible case on two single-token strings."""

    assert normalized_wer("alpha", "bravo") == 1.0
