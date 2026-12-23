"""Versioned structural contracts for public VARTA issuer-level CSV registers.

Column names were read from the exact main revision recorded per entry. These
contracts validate structure only; they do not assert that the source is current,
complete, authoritative, legally correct or suitable for investor matching.
"""
from __future__ import annotations

from typing import Any

SOURCE_REVISION = "28dd4cfd42024044f71437b6bbca292653bd181e"


def _contract(
    schema_id: str,
    source_path: str,
    columns: tuple[str, ...],
    required: tuple[str, ...],
    keys: tuple[str, ...],
) -> dict[str, Any]:
    return {
        "schema_id": schema_id,
        "schema_version": 1,
        "source_path": source_path,
        "source_revision": SOURCE_REVISION,
        "required_columns": list(required),
        "optional_columns": [column for column in columns if column not in required],
        "key_columns": list(keys),
        "allow_extra_columns": False,
        "columns": list(columns),
        "scope": "public_issuer_level_only",
    }


_CATALOGUE = {
    "issuer-dividend-disclosures.csv": _contract(
        "varta_issuer_dividend_disclosures",
        "data/forgotten-shareholders/issuer-dividend-disclosures.csv",
        ("record_id", "issuer_name", "record_type", "financial_year", "disclosure_date",
         "dividend_year_or_period", "unpaid_amount", "amount_unit", "transfer_due_date",
         "security_or_share_note", "evidence_status", "source_title", "source_url", "review_note"),
        ("record_id", "issuer_name", "record_type", "financial_year", "evidence_status",
         "source_title", "source_url"),
        ("record_id",),
    ),
    "issuer-iepfevidence-register.csv": _contract(
        "varta_issuer_iepf_evidence",
        "data/forgotten-shareholders/issuer-iepfevidence-register.csv",
        ("record_id", "issuer_name", "form_or_evidence_type", "financial_year_or_period",
         "public_evidence_date", "public_evidence_description", "evidence_status",
         "source_title", "source_url", "personal_data_policy", "verification_note"),
        ("record_id", "issuer_name", "form_or_evidence_type", "evidence_status",
         "source_title", "source_url", "personal_data_policy"),
        ("record_id",),
    ),
    "delisting-evidence-register.csv": _contract(
        "varta_delisting_evidence",
        "data/forgotten-shareholders/delisting-evidence-register.csv",
        ("event_id", "varta_id", "issuer_name", "event_type", "reported_effective_date",
         "exchange", "evidence_status", "source_title", "source_url", "what_is_known",
         "what_remains_unverified"),
        ("event_id", "varta_id", "issuer_name", "event_type", "evidence_status",
         "source_title", "source_url"),
        ("event_id",),
    ),
    "issuer-verification-register.csv": _contract(
        "varta_issuer_verification",
        "data/forgotten-shareholders/issuer-verification-register.csv",
        ("varta_id", "notice_name", "candidate_entity_name", "candidate_cin",
         "candidate_exchange_code", "identity_evidence_status", "legal_identity_assessment",
         "historical_exchange_evidence", "current_status", "linked_verified_history_events",
         "primary_source_urls", "other_source_urls", "source_assessment", "next_verification",
         "claim_tool_linkage", "identifier_or_status_conflict", "provenance_status",
         "varta_reviewed_on"),
        ("varta_id", "notice_name", "identity_evidence_status", "provenance_status",
         "varta_reviewed_on"),
        ("varta_id",),
    ),
    "issuer-identity-evidence.csv": _contract(
        "varta_issuer_identity_evidence",
        "data/forgotten-shareholders/issuer-identity-evidence.csv",
        ("varta_id", "notice_name", "candidate_entity_name", "candidate_cin",
         "candidate_exchange_code", "source_class", "source_url", "identity_assessment",
         "next_verification", "provenance_status", "varta_reviewed_on"),
        ("varta_id", "notice_name", "source_class", "source_url", "identity_assessment",
         "provenance_status", "varta_reviewed_on"),
        ("varta_id", "source_class", "source_url"),
    ),
    "company-name-successor-events.csv": _contract(
        "varta_company_name_successor_events",
        "data/forgotten-shareholders/company-name-successor-events.csv",
        ("event_id", "old_legal_name", "new_legal_name", "cin", "old_isin", "new_isin",
         "event_type", "effective_date", "exchange_notice_date", "evidence_status",
         "source_title", "source_url", "review_note", "old_cin", "new_cin", "demat_isin",
         "merger_effective_date", "varta_reviewed_on", "alternate_old_name"),
        ("event_id", "old_legal_name", "new_legal_name", "event_type", "evidence_status",
         "source_title", "source_url"),
        ("event_id",),
    ),
    "corporate-action-history.csv": _contract(
        "varta_corporate_action_history",
        "data/forgotten-shareholders/corporate-action-history.csv",
        ("action_id", "issuer_name", "cin", "security_name", "isin", "action_type",
         "announcement_date", "record_date", "ex_date", "effective_date", "old_ratio",
         "new_ratio", "cash_consideration", "evidence_status", "source_title", "source_url",
         "page_or_clause_note", "review_note"),
        ("action_id", "issuer_name", "action_type", "evidence_status", "source_title",
         "source_url"),
        ("action_id",),
    ),
    "issuer-year-coverage.csv": _contract(
        "varta_issuer_year_coverage",
        "data/forgotten-shareholders/issuer-year-coverage.csv",
        ("varta_id", "issuer_name", "financial_year", "annual_report_status", "iepf2_status",
         "iepf4_status", "unclaimed_suspense_notice_status", "rta_status", "document_url",
         "filing_date", "last_checked", "research_note", "provenance_status", "varta_reviewed_on"),
        ("varta_id", "issuer_name", "financial_year", "provenance_status"),
        ("varta_id", "financial_year"),
    ),
    "company-history-events.csv": _contract(
        "varta_company_history_events",
        "data/forgotten-shareholders/company-history-events.csv",
        ("event_id", "varta_id", "old_legal_name", "new_legal_name", "event_type",
         "cin_before", "cin_after", "isin_before", "isin_after", "exchange_before",
         "exchange_after", "announcement_date", "effective_date", "source_authority",
         "source_title", "source_url", "source_page_or_clause", "evidence_class",
         "verification_status", "review_notes"),
        ("event_id", "varta_id", "event_type", "source_authority", "source_title",
         "source_url", "evidence_class", "verification_status"),
        ("event_id",),
    ),
    "iepf-issuer-filing-index.csv": _contract(
        "varta_iepf_issuer_filing_index",
        "data/forgotten-shareholders/iepf-issuer-filing-index.csv",
        ("varta_id", "notice_company_name", "form_type", "financial_year", "cin_verified",
         "issuer_filing_status", "aggregate_amount_status", "aggregate_shares_status",
         "official_service_url", "evidence_requirement", "last_reviewed",
         "public_disclosure_note", "disclosure_financial_year", "disclosure_source_title",
         "disclosure_source_url", "disclosure_evidence_class"),
        ("varta_id", "notice_company_name", "form_type", "financial_year",
         "issuer_filing_status", "evidence_requirement"),
        ("varta_id", "form_type", "financial_year"),
    ),
    "iepf-public-disclosures.csv": _contract(
        "varta_iepf_public_disclosures",
        "data/forgotten-shareholders/iepf-public-disclosures.csv",
        ("varta_id", "issuer_name", "financial_year", "disclosure_type", "disclosure_note",
         "publication_date", "source_title", "source_url", "evidence_class", "scope_note"),
        ("varta_id", "issuer_name", "financial_year", "disclosure_type", "source_title",
         "source_url", "evidence_class"),
        ("varta_id", "financial_year", "disclosure_type", "source_url"),
    ),
    "company-identity-aliases.csv": _contract(
        "varta_company_identity_aliases",
        "data/forgotten-shareholders/company-identity-aliases.csv",
        ("varta_id", "canonical_issuer_label", "alias_or_variant", "alias_type", "cin",
         "identity_status", "evidence_source", "effective_date", "merge_decision"),
        ("varta_id", "canonical_issuer_label", "alias_or_variant", "alias_type",
         "identity_status", "evidence_source", "merge_decision"),
        ("varta_id", "alias_or_variant", "alias_type"),
    ),
    "issuer-rta-contacts.csv": _contract(
        "varta_issuer_rta_contacts",
        "data/forgotten-shareholders/issuer-rta-contacts.csv",
        ("contact_id", "issuer_name", "cin", "rta_name", "rta_email", "rta_phone",
         "issuer_investor_url", "claim_instructions_url", "last_checked_date",
         "evidence_status", "source_note", "provenance_status", "varta_reviewed_on"),
        ("contact_id", "issuer_name", "rta_name", "last_checked_date", "evidence_status",
         "provenance_status"),
        ("contact_id",),
    ),
    "sebi-vanishing-notice-1999.csv": _contract(
        "varta_sebi_vanishing_notice_1999",
        "data/forgotten-shareholders/sebi-vanishing-notice-1999.csv",
        ("varta_id", "company_name_as_published", "notice_date", "source", "record_type",
         "bse_listing_verified", "cin_verified", "current_status_verified", "notes"),
        ("varta_id", "company_name_as_published", "notice_date", "source", "record_type"),
        ("varta_id",),
    ),
}


def public_register_contracts() -> dict[str, dict[str, Any]]:
    """Return defensive copies of the 14 observed public-register contracts."""
    return {
        filename: {
            **contract,
            "required_columns": list(contract["required_columns"]),
            "optional_columns": list(contract["optional_columns"]),
            "key_columns": list(contract["key_columns"]),
            "columns": list(contract["columns"]),
        }
        for filename, contract in _CATALOGUE.items()
    }
