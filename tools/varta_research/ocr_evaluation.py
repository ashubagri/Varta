"""Dependency-free synthetic OCR evaluation metrics.

This module evaluates supplied reference/hypothesis pairs only. It does not
download, load or run Tesseract, Gemma, model weights or language data.
"""
from __future__ import annotations

from collections import defaultdict
import unicodedata
from typing import Any

_SUPPORTED_LABELS = {"eng", "hin", "marathi", "marwari"}


def _normalise(text: str) -> str:
    return " ".join(unicodedata.normalize("NFC", text).casefold().split())


def _edit_distance(reference: str, hypothesis: str) -> int:
    if len(reference) < len(hypothesis):
        reference, hypothesis = hypothesis, reference
    previous = list(range(len(hypothesis) + 1))
    for row_index, ref_char in enumerate(reference, start=1):
        current = [row_index]
        for column_index, hyp_char in enumerate(hypothesis, start=1):
            current.append(min(
                current[-1] + 1,
                previous[column_index] + 1,
                previous[column_index - 1] + (ref_char != hyp_char),
            ))
        previous = current
    return previous[-1]


def _measure(pairs: list[tuple[str, str]]) -> dict[str, Any]:
    char_errors = char_count = word_errors = word_count = 0
    for reference, hypothesis in pairs:
        char_errors += _edit_distance(reference, hypothesis)
        char_count += len(reference)
        ref_words = reference.split()
        hyp_words = hypothesis.split()
        word_errors += _edit_distance(ref_words, hyp_words)
        word_count += len(ref_words)
    return {
        "samples": len(pairs),
        "character_errors": char_errors,
        "reference_characters": char_count,
        "cer": round(char_errors / char_count, 6) if char_count else 0.0,
        "word_errors": word_errors,
        "reference_words": word_count,
        "wer": round(word_errors / word_count, 6) if word_count else 0.0,
    }


def evaluate_synthetic_ocr(
    cases: list[dict[str, str]],
) -> dict[str, Any]:
    """Return aggregate and per-language CER/WER without echoing document text."""
    if not isinstance(cases, list) or not cases:
        raise ValueError("at least one OCR evaluation case is required")
    grouped: dict[str, list[tuple[str, str]]] = defaultdict(list)
    all_pairs: list[tuple[str, str]] = []
    for index, case in enumerate(cases):
        if not isinstance(case, dict):
            raise TypeError(f"case {index} must be an object")
        language = case.get("language")
        reference = case.get("reference")
        hypothesis = case.get("hypothesis")
        if language not in _SUPPORTED_LABELS:
            raise ValueError(f"case {index} has an unsupported language label")
        if (not isinstance(reference, str) or not reference.strip()
                or not isinstance(hypothesis, str)):
            raise ValueError(f"case {index} requires non-empty reference and text hypothesis")
        pair = (_normalise(reference), _normalise(hypothesis))
        grouped[language].append(pair)
        all_pairs.append(pair)
    return {
        "overall": _measure(all_pairs),
        "by_language": {
            language: _measure(grouped[language]) for language in sorted(grouped)
        },
        "warning": (
            "Synthetic OCR metric harness only. It does not measure any OCR engine, "
            "prove language coverage or validate legal/financial document content."
        ),
    }
