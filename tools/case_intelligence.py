"""Validation helpers for VARTA's private case data contract.

This module validates synthetic/test records only. It does not process or store
client documents and must never be used to publish personal data.
"""
from __future__ import annotations

from typing import Any

EVIDENCE_STATUSES = {
    "verified", "partial", "unverified", "conflicting", "restricted", "not_checked"
}
ISSUER_STATUSES = {"identified", "probable", "unidentified", "conflicting"}


def validate_evidence_item(item: dict[str, Any]) -> list[str]:
    """Return validation errors for a single evidence-ledger item."""
    errors: list[str] = []
    required = (
        "evidence_id", "document_vault_ref", "document_sha256",
        "document_type", "source_class", "received_at",
        "verification_status", "access_scope", "contains_personal_data",
    )
    for key in required:
        value = item.get(key)
        if key not in item or value is None or (isinstance(value, str) and not value.strip()):
            errors.append(f"missing:{key}")
    digest = str(item.get("document_sha256", ""))
    if digest and (len(digest) != 64 or any(c not in "0123456789abcdefABCDEF" for c in digest)):
        errors.append("invalid:document_sha256")
    if item.get("verification_status") not in EVIDENCE_STATUSES:
        errors.append("invalid:verification_status")
    if item.get("access_scope") != "private":
        errors.append("privacy:case_evidence_must_be_private")
    if not isinstance(item.get("contains_personal_data"), bool):
        errors.append("missing_or_invalid:contains_personal_data")
    return errors


def validate_lead(item: dict[str, Any]) -> list[str]:
    """Prevent unsupported issuer attribution and accidental lead aggregation."""
    errors: list[str] = []
    for key in ("lead_id", "lead_type", "amount_status", "issuer_status", "evidence_ids"):
        if key not in item:
            errors.append(f"missing:{key}")
    status = item.get("issuer_status")
    if status not in ISSUER_STATUSES:
        errors.append("invalid:issuer_status")
    if status == "unidentified" and item.get("issuer_entity_ref"):
        errors.append("identity:unidentified_lead_cannot_have_issuer_entity_ref")
    if status == "identified" and not item.get("issuer_entity_ref"):
        errors.append("identity:identified_lead_requires_issuer_entity_ref")
    if item.get("amount") is not None and item.get("amount") < 0:
        errors.append("invalid:negative_amount")
    return errors


def leads_must_remain_separate(leads: list[dict[str, Any]]) -> list[str]:
    """Check unique lead IDs; matching names/addresses are not merge keys."""
    ids = [lead.get("lead_id") for lead in leads]
    errors: list[str] = []
    if len(ids) != len(set(ids)):
        errors.append("leads:duplicate_lead_id")
    return errors
