"""Fail-closed, standard-library contracts for VARTA's offline research pipeline.

All classifier outputs are candidates, never proof of issuer identity, ownership or
entitlement. No network, filesystem, model, or external service access occurs here.
"""
from __future__ import annotations

from datetime import datetime
import math
import re
from typing import Any
from urllib.parse import urlparse

_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_RULES = {
    "iepf_transfer": (
        re.compile(r"\btransfer(?:red)?\s+to\s+IEPF\b", re.I),
        re.compile(r"\bunpaid\s+dividend\b", re.I),
        re.compile(r"\bInvestor Education and Protection Fund\b", re.I),
    ),
    "annual_report": (
        re.compile(r"\bannual report\b", re.I),
        re.compile(r"\bdirectors'? report\b", re.I),
        re.compile(r"\bauditor'?s report\b", re.I),
    ),
    "corporate_action": (
        re.compile(r"\bbonus issue\b", re.I),
        re.compile(r"\bsplit of shares\b", re.I),
        re.compile(r"\bmerger\b", re.I),
        re.compile(r"\bdemerger\b", re.I),
        re.compile(r"\bright issue\b", re.I),
    ),
    "exchange_notice": (
        re.compile(r"\bexchange notice\b", re.I),
        re.compile(r"\btrading suspension\b", re.I),
        re.compile(r"\bdelisting\b", re.I),
        re.compile(r"\bBSE Limited\b|\bNational Stock Exchange\b", re.I),
    ),
}


def classify_document_candidate(text: str) -> dict[str, Any]:
    """Return a conservative document-type candidate; abstain on ties/weak evidence."""
    if not isinstance(text, str) or not text.strip():
        return {"candidate_type": None, "score": 0.0, "status": "abstain",
                "matched_signals": []}
    scores = {
        label: [pattern.pattern for pattern in patterns if pattern.search(text)]
        for label, patterns in _RULES.items()
    }
    ranked = sorted(((len(hits), label, hits) for label, hits in scores.items()),
                    reverse=True)
    best_count, best_label, hits = ranked[0]
    second_count = ranked[1][0]
    if best_count < 2 or best_count == second_count:
        return {"candidate_type": None, "score": 0.0, "status": "abstain",
                "matched_signals": []}
    score = min(0.95, 0.55 + 0.15 * best_count)
    return {"candidate_type": best_label, "score": round(score, 2),
            "status": "candidate_only", "matched_signals": hits}


def evaluate_candidate_classifier(cases: list[dict[str, str | None]]) -> dict[str, Any]:
    """Evaluate labelled synthetic cases, including abstention and selective accuracy.

    Every case must explicitly provide text and an expected label. Use expected=None
    for a negative/unclassified example. Metrics never include source text.
    """
    if not isinstance(cases, list) or not cases:
        raise ValueError("at least one labelled synthetic evaluation case is required")
    labels = sorted(_RULES)
    validated: list[tuple[str, str | None]] = []
    for index, case in enumerate(cases):
        if not isinstance(case, dict):
            raise TypeError(f"case {index} must be an object")
        if "text" not in case or not isinstance(case["text"], str):
            raise ValueError(f"case {index} requires text as a string")
        if "expected" not in case:
            raise ValueError(f"case {index} requires an explicit expected label or None")
        expected = case["expected"]
        if expected is not None and expected not in _RULES:
            raise ValueError(f"case {index} has an unsupported expected label")
        validated.append((case["text"], expected))

    metrics: dict[str, dict[str, int | float]] = {}
    abstention_count = candidate_count = correct_candidate_count = 0
    for text, actual in validated:
        predicted = classify_document_candidate(text)
        if predicted["status"] == "abstain":
            abstention_count += 1
            guess = None
        else:
            candidate_count += 1
            guess = predicted["candidate_type"]
            correct_candidate_count += int(guess == actual)
    for label in labels:
        tp = fp = fn = 0
        for text, actual in validated:
            predicted = classify_document_candidate(text)
            guess = predicted["candidate_type"] if predicted["status"] == "candidate_only" else None
            tp += int(guess == label and actual == label)
            fp += int(guess == label and actual != label)
            fn += int(guess != label and actual == label)
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        metrics[label] = {"true_positive": tp, "false_positive": fp,
                          "false_negative": fn, "precision": round(precision, 4),
                          "recall": round(recall, 4)}
    total = len(validated)
    return {
        "case_count": total,
        "labels": metrics,
        "abstention_count": abstention_count,
        "abstention_rate": round(abstention_count / total, 4),
        "candidate_count": candidate_count,
        "candidate_coverage": round(candidate_count / total, 4),
        "selective_accuracy": round(
            correct_candidate_count / candidate_count, 4
        ) if candidate_count else 0.0,
        "warning": (
            "Synthetic baseline only. Coverage and selective accuracy describe "
            "this labelled fixture set, not real-world or production performance."
        ),
    }


def validate_page_evidence(record: dict[str, Any]) -> list[str]:
    """Validate provenance/citation fields without asserting source authority or truth."""
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["page evidence must be an object"]
    for field in ("source_id", "publisher", "source_url", "retrieved_at",
                  "source_sha256", "page_number", "content_kind", "review_status"):
        value = record.get(field)
        if value is None or value == "" or (isinstance(value, str) and not value.strip()):
            errors.append(f"missing required field: {field}")
    digest = record.get("source_sha256")
    if digest is not None and (not isinstance(digest, str) or not _SHA256.fullmatch(digest)):
        errors.append("source_sha256 must be 64 lowercase hexadecimal characters")
    url = record.get("source_url")
    if url:
        parsed = urlparse(url) if isinstance(url, str) else None
        if (parsed is None or parsed.scheme != "https" or not parsed.hostname
                or parsed.username is not None or parsed.password is not None):
            errors.append("source_url must be HTTPS without embedded credentials")
    retrieved = record.get("retrieved_at")
    if retrieved:
        try:
            timestamp = datetime.fromisoformat(str(retrieved).replace("Z", "+00:00"))
            if timestamp.tzinfo is None or timestamp.utcoffset() is None:
                errors.append("retrieved_at must include a timezone")
        except ValueError:
            errors.append("retrieved_at must be ISO-8601")
    page = record.get("page_number")
    if isinstance(page, bool) or not isinstance(page, int) or page < 1:
        errors.append("page_number must be a positive integer")
    if record.get("content_kind") not in ("extracted_text", "model_inference", "human_annotation"):
        errors.append("content_kind must distinguish extraction, inference or annotation")
    if record.get("review_status") not in ("not_reviewed", "reviewed", "rejected"):
        errors.append("review_status is not an allowed review state")
    confidence = record.get("confidence")
    if confidence is not None and (isinstance(confidence, bool)
            or not isinstance(confidence, (int, float)) or not 0 <= confidence <= 1):
        errors.append("confidence must be between 0 and 1")
    return errors


def validate_tool_request(tool_name: str, arguments: dict[str, Any],
                          contracts: dict[str, dict[str, tuple[str, ...]]]) -> list[str]:
    """Enforce an explicit tool allowlist and exact required/allowed argument names."""
    if not isinstance(contracts, dict):
        return ["tool contracts must be an object"]
    if not isinstance(tool_name, str) or tool_name not in contracts:
        return ["tool is not allowlisted"]
    if not isinstance(arguments, dict):
        return ["tool arguments must be an object"]
    contract = contracts[tool_name]
    if not isinstance(contract, dict):
        return ["tool contract must be an object"]
    required_raw = contract.get("required", ())
    allowed_raw = contract.get("allowed", ())
    sequence_types = (tuple, list, set, frozenset)
    if (not isinstance(required_raw, sequence_types)
            or not isinstance(allowed_raw, sequence_types)
            or any(not isinstance(name, str) or not name for name in required_raw)
            or any(not isinstance(name, str) or not name for name in allowed_raw)):
        return ["tool contract argument names must be non-empty strings"]
    required = set(required_raw)
    allowed = set(allowed_raw)
    if not required.issubset(allowed):
        return ["required tool arguments must also be allowlisted"]
    supplied = set(arguments)
    errors = []
    if not required.issubset(supplied):
        errors.append("missing required tool arguments")
    if not supplied.issubset(allowed):
        errors.append("unexpected tool arguments")

    type_contract = contract.get("types")
    if type_contract is not None:
        if not isinstance(type_contract, dict):
            return errors + ["tool argument types must be an object"]
        if set(type_contract) != allowed:
            return errors + ["every allowlisted tool argument must have an explicit type"]
        supported_types = {"str", "int", "bool", "number", "object", "array"}
        if any(kind not in supported_types for kind in type_contract.values()):
            return errors + ["tool argument type is not supported"]
        for name, value in arguments.items():
            expected_type = type_contract.get(name)
            valid = True
            if expected_type == "str":
                valid = isinstance(value, str) and bool(value.strip()) and value == value.strip() and len(value) <= 1024
            elif expected_type == "int":
                valid = isinstance(value, int) and not isinstance(value, bool)
            elif expected_type == "bool":
                valid = isinstance(value, bool)
            elif expected_type == "number":
                valid = (isinstance(value, (int, float)) and not isinstance(value, bool)
                         and math.isfinite(value))
            elif expected_type == "object":
                valid = isinstance(value, dict)
            elif expected_type == "array":
                valid = isinstance(value, list)
            if not valid:
                errors.append(f"tool argument has invalid type or value: {name}")
    return errors


def validate_answer_citations(answer: str, cited_pages: list[tuple[str, int]],
                              abstained: bool = False) -> list[str]:
    """Require at least one page citation for non-abstaining research answers."""
    if abstained:
        return []
    if not isinstance(answer, str) or not answer.strip():
        return ["answer is empty"]
    if not isinstance(cited_pages, list):
        return ["citations must be a list"]
    if not cited_pages:
        return ["non-abstaining answer requires at least one page citation"]
    for citation in cited_pages:
        if (not isinstance(citation, (tuple, list)) or len(citation) != 2
                or not isinstance(citation[0], str) or not citation[0].strip()
                or isinstance(citation[1], bool) or not isinstance(citation[1], int)
                or citation[1] < 1):
            return ["citation must contain a source id and positive page number"]
    return []


# This is a deliberately limited synthetic-fixture redactor, not a complete DLP system.
_PII_PATTERNS = (
    ("PAN", re.compile(
        r"\bPAN(?:\s*(?:NO\.?|NUMBER))?\s*[:#-]?\s*"
        r"[A-Z](?:[ -]?[A-Z]){4}\s*[0-9](?:[ -]?[0-9]){3}\s*[A-Z]\b",
        re.I,
    )),
    ("EMAIL", re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)),
    ("AADHAAR_LIKE", re.compile(
        r"\b(?:AADHAAR|UID)\s*(?:NO\.?|NUMBER)?\s*[:#-]?\s*"
        r"(?:\d[ -]?){11}\d\b",
        re.I,
    )),
    ("INDIAN_PHONE_LIKE", re.compile(
        r"\b(?:PHONE|MOBILE|MOB|CONTACT)\s*(?:NO\.?|NUMBER)?\s*[:#-]?\s*"
        r"(?:\+91[ -]?)?[6-9]\d{9}\b",
        re.I,
    )),
)


def redact_synthetic_pii(text: str) -> dict[str, Any]:
    """Mask common synthetic patterns and report categories; never log original values."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    redacted = text
    found: list[str] = []
    for label, pattern in _PII_PATTERNS:
        redacted, count = pattern.subn(f"[REDACTED_{label}]", redacted)
        if count:
            found.append(label)
    return {"redacted_text": redacted, "categories": sorted(set(found)),
            "status": "limited_pattern_redaction",
            "warning": "Not comprehensive; human review and a separately approved DLP system are required."}



def evaluate_redaction_cases(cases: list[dict[str, Any]]) -> dict[str, Any]:
    """Measure category-level detection on synthetic, pre-labelled test cases.

    Input text is never copied into the returned metrics. This measures only
    category presence, not exact span quality or real-world DLP effectiveness.
    """
    if not isinstance(cases, list):
        raise TypeError("cases must be a list")
    labels = {label for label, _ in _PII_PATTERNS}
    totals = {label: {"true_positive": 0, "false_positive": 0, "false_negative": 0}
              for label in sorted(labels)}
    for index, case in enumerate(cases):
        if not isinstance(case, dict) or not isinstance(case.get("text"), str):
            raise ValueError(f"case {index} must contain text")
        expected = case.get("expected_categories")
        if (not isinstance(expected, (list, tuple, set))
                or any(not isinstance(label, str) or label not in labels for label in expected)):
            raise ValueError(f"case {index} has invalid expected_categories")
        actual = set(expected)
        predicted = set(redact_synthetic_pii(case["text"])["categories"])
        for label in labels:
            totals[label]["true_positive"] += int(label in actual and label in predicted)
            totals[label]["false_positive"] += int(label not in actual and label in predicted)
            totals[label]["false_negative"] += int(label in actual and label not in predicted)
    for values in totals.values():
        tp, fp, fn = values["true_positive"], values["false_positive"], values["false_negative"]
        values["precision"] = round(tp / (tp + fp), 4) if tp + fp else 0.0
        values["recall"] = round(tp / (tp + fn), 4) if tp + fn else 0.0
    return {
        "case_count": len(cases),
        "categories": totals,
        "warning": "Synthetic category-level evaluation only; not a validated DLP system.",
    }



def evaluate_redaction_spans(cases: list[dict[str, Any]]) -> dict[str, Any]:
    """Measure exact category/start/end span precision and recall on synthetic text.

    Expected spans are supplied by the fixture author. No source text or span
    contents are returned. Exact-boundary mismatches count as one FP and one FN.
    """
    if not isinstance(cases, list):
        raise TypeError("cases must be a list")
    labels = {label for label, _ in _PII_PATTERNS}
    totals = {
        label: {"true_positive": 0, "false_positive": 0, "false_negative": 0}
        for label in sorted(labels)
    }
    for index, case in enumerate(cases):
        if not isinstance(case, dict) or not isinstance(case.get("text"), str):
            raise ValueError(f"case {index} must contain text")
        text = case["text"]
        expected_raw = case.get("expected_spans")
        if not isinstance(expected_raw, list):
            raise ValueError(f"case {index} expected_spans must be a list")
        expected: set[tuple[str, int, int]] = set()
        for span in expected_raw:
            if not isinstance(span, dict):
                raise ValueError(f"case {index} contains a malformed expected span")
            label, start, end = span.get("category"), span.get("start"), span.get("end")
            if (label not in labels or isinstance(start, bool) or not isinstance(start, int)
                    or isinstance(end, bool) or not isinstance(end, int)
                    or start < 0 or end <= start or end > len(text)):
                raise ValueError(f"case {index} contains an invalid expected span")
            expected.add((label, start, end))
        predicted: set[tuple[str, int, int]] = set()
        for label, pattern in _PII_PATTERNS:
            predicted.update(
                (label, match.start(), match.end())
                for match in pattern.finditer(text)
            )
        for label in labels:
            actual_label = {span for span in expected if span[0] == label}
            predicted_label = {span for span in predicted if span[0] == label}
            totals[label]["true_positive"] += len(actual_label & predicted_label)
            totals[label]["false_positive"] += len(predicted_label - actual_label)
            totals[label]["false_negative"] += len(actual_label - predicted_label)
    for values in totals.values():
        tp, fp, fn = values["true_positive"], values["false_positive"], values["false_negative"]
        values["precision"] = round(tp / (tp + fp), 4) if tp + fp else 0.0
        values["recall"] = round(tp / (tp + fn), 4) if tp + fn else 0.0
    return {
        "case_count": len(cases),
        "categories": totals,
        "matching": "exact category and character offsets",
        "warning": "Synthetic exact-span evaluation only; not a validated DLP system.",
    }
