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

def validate_holding_event(item: dict[str, Any]) -> list[str]:
    """Validate quantity calculations without treating them as proof of allotment."""
    errors: list[str] = []
    if item.get("ratio_denominator") is not None and item.get("ratio_denominator") <= 0:
        errors.append("holding:ratio_denominator_must_be_positive")
    status = item.get("quantity_status")
    if status == "calculated_only" and item.get("confirmed_allotted_quantity") is not None:
        errors.append("holding:calculation_is_not_allotment_confirmation")
    if status in {"issuer_confirmed", "depository_confirmed"}:
        if item.get("confirmed_allotted_quantity") is None:
            errors.append("holding:confirmed_status_requires_confirmed_quantity")
        if not item.get("evidence_ids"):
            errors.append("holding:confirmed_status_requires_evidence")
    if status == "not_verified" and item.get("confirmed_allotted_quantity") is not None:
        errors.append("holding:unverified_quantity_cannot_be_marked_confirmed")
    return errors


def validate_dividend_event(item: dict[str, Any]) -> list[str]:
    """Require direct evidence for paid or IEPF-transferred dividend states."""
    errors: list[str] = []
    status = item.get("status")
    if status == "paid":
        if item.get("paid_amount") is None:
            errors.append("dividend:paid_status_requires_paid_amount")
        if not item.get("evidence_ids"):
            errors.append("dividend:paid_status_requires_evidence")
    if status == "transferred_to_iepfa":
        if not item.get("transfer_date"):
            errors.append("dividend:iepfa_transfer_requires_transfer_date")
        if not item.get("filing_reference"):
            errors.append("dividend:iepfa_transfer_requires_filing_reference")
        if not item.get("evidence_ids"):
            errors.append("dividend:iepfa_transfer_requires_evidence")
    if item.get("unpaid_amount") is not None and item.get("unpaid_amount") < 0:
        errors.append("dividend:unpaid_amount_cannot_be_negative")
    return errors


def validate_objection(item: dict[str, Any]) -> list[str]:
    """Keep an objection open until an authority's disposition is evidenced."""
    errors: list[str] = []
    if not item.get("authority_ref"):
        errors.append("objection:authority_reference_required")
    if not item.get("next_action"):
        errors.append("objection:next_action_required")
    if item.get("status") in {"accepted", "rejected", "withdrawn"} and not item.get("evidence_ids"):
        errors.append("objection:closed_status_requires_disposition_evidence")
    return errors


def validate_authority_route(item: dict[str, Any]) -> list[str]:
    """Require official-source evidence before marking a route verified."""
    errors: list[str] = []
    if item.get("status") == "verified" and not item.get("official_source_evidence_ids"):
        errors.append("authority:verified_route_requires_official_source")
    if item.get("authority_type") == "unresolved" and item.get("status") == "verified":
        errors.append("authority:unresolved_type_cannot_be_verified")
    return errors


def validate_case_record(record: dict[str, Any]) -> list[str]:
    """Check cross-references and private evidence boundaries in a case record."""
    errors: list[str] = []
    if record.get("privacy_class") != "private_client_case":
        errors.append("case:privacy_class_must_be_private_client_case")
    leads = record.get("leads", [])
    evidence = record.get("evidence", [])
    evidence_ids = [item.get("evidence_id") for item in evidence]
    if len(evidence_ids) != len(set(evidence_ids)):
        errors.append("case:duplicate_evidence_id")
    errors.extend(leads_must_remain_separate(leads))
    for item in evidence:
        errors.extend(validate_evidence_item(item))
    for item in leads:
        errors.extend(validate_lead(item))
    known = set(evidence_ids)
    collections = (
        ("leads", "evidence_ids"),
        ("issuer_links", "evidence_ids"),
        ("holding_events", "evidence_ids"),
        ("dividend_events", "evidence_ids"),
        ("objections", "evidence_ids"),
    )
    for collection_name, field in collections:
        for index, item in enumerate(record.get(collection_name, [])):
            for evidence_id in item.get(field, []):
                if evidence_id not in known:
                    errors.append(f"case:unknown_evidence_reference:{collection_name}:{index}:{evidence_id}")
    for item in record.get("holding_events", []):
        errors.extend(validate_holding_event(item))
    for item in record.get("dividend_events", []):
        errors.extend(validate_dividend_event(item))
    for item in record.get("objections", []):
        errors.extend(validate_objection(item))
    route = record.get("authority_route")
    if route:
        errors.extend(validate_authority_route(route))
    for action in record.get("actions", []):
        if action.get("action_type") in {"send_letter", "filing"}:
            if action.get("status") == "completed" and not action.get("approval_reference"):
                errors.append("action:external_submission_requires_approval_reference")
            if action.get("human_approval_required") is not True:
                errors.append("action:external_submission_must_require_human_approval")
    return errors

