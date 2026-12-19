# MCA open issuer-identity datasets: integration specification

**Research date:** 2026-12-20  
**Primary source:** Ministry of Corporate Affairs, Corporate Data Management (CDM) Portal, *Data Framework Datasets for upload* catalogue, dated 2026-11-20.  
**Source URL:** https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf  
**Portal:** https://www.mcacdm.nic.in/company-master-details  
**Evidence status:** verified for what the catalogue states; actual downloadable row-level coverage and update cadence are not independently verified in this note.

## 1. Relevant catalogue findings

| Catalogue dataset | Catalogue page | Listed access | Catalogue count | VARTA use |
|---|---:|---|---:|---|
| Company Master Dataset (MCA-21) | 2 | CAT-1 open | 5,825,126 | Current legal-entity baseline and CIN-keyed company attributes |
| Name Reservation & Name Change Dataset (MCA-21) | 3 | CAT-1 open | 3,047,988 | Candidate former/current-name events linked by CIN and effective date |
| IEPF-2 Corporate Entity and Compliance Master | 1 | CAT-3 restricted | 57,874 | Do not ingest restricted rows; public issuer disclosures remain separate evidence |
| IEPF-1 Financial Transaction and Remittance Details | 1 | CAT-3 restricted | 109,293 | Do not ingest restricted rows |
| IEPF-4 Share Transaction Details | 1 | CAT-3 restricted | 24,397 | Do not ingest investor-wise rows or personal identifiers |
| IEPF-5 Claims and E-Verification Details | 1 | CAT-3 restricted | 367,420 | Do not ingest claimant or bank/demat details |

Counts above are catalogue-reported approximate volumes, not verified counts of downloadable records, unique issuers, active listed issuers, or historical securities. Do not use them as VARTA coverage metrics.

## 2. Proposed lawful integration

1. Obtain the CAT-1 Company Master and Name Reservation/Name Change data only through the CDM portal's permitted public export route and applicable terms. The portal currently presents a CAPTCHA-protected export interface; do not automate CAPTCHA bypass or infer that a listed dataset is freely downloadable without restriction.
2. Preserve each downloaded source as an immutable, versioned ingestion batch outside any public personal-data repository. Public repository outputs must contain only issuer-level fields permitted for publication.
3. Normalize CIN as the legal-entity join key. Retain raw name strings, source row IDs, event dates, source vintage, retrieval timestamp and source-file SHA-256. Do not merge entities solely on similar names.
4. Represent each name change as a dated event, not as destructive replacement of the old name. Keep name reservation/proposal separate from approved/effective legal name change unless the source explicitly establishes approval and effective date.
5. Reconcile CAT-1 candidates against issuer filings, MCA master records, BSE/NSE issuer notices and other primary evidence. Store source-specific conflicts instead of selecting a preferred value silently.
6. Keep security identity separate from company identity: CIN does not establish an ISIN, scrip code, listing period, suspension, revocation/restoration, delisting, relisting or successor security.
7. Do not infer corporate-action entitlement or actual allotment from name/CIN continuity. Scheme, exchange, depository, issuer or RTA evidence is still required.
8. Keep restricted IEPF datasets out of public ingestion. Use public issuer-level IEPF disclosures only where lawfully accessible, with filing reference, issuer identity, publication date, retrieval date and evidence status.

## 3. Required record and reconciliation fields

Minimum issuer-event fields:

- `cin` (normalized key; preserve raw source value)
- `source_company_name` and `normalized_company_name`
- `event_type` (current_master_observation, proposed_name, approved_name_change, effective_name_change, status_change, conflict)
- `event_date` and `date_type` (filing, approval, effective, observation)
- `source_title`, `source_url`, `source_published_date`, `retrieved_at`
- `source_page_or_row`, `source_file_sha256`, `source_vintage`
- `verification_status` (verified, partial, unresolved, conflicting, restricted, not_checked)
- `verification_rationale`, `conflict_group_id`, `next_action`

Do not publish personal contact fields, signatory/user details, PAN/DIN or other personal information from broader catalogue descriptions. Filter to the minimum issuer-level fields needed for legal identity research.

## 4. Quality gates

- Reject name-change events without a CIN or preserve them as unresolved candidates; never fabricate a CIN.
- Reject event dates that cannot be parsed, while retaining the raw source value and a validation error.
- Detect duplicate source rows by source identifier/hash and retain provenance for deduplication.
- Flag multiple names/effective dates for one CIN as conflicts until primary records resolve them.
- Keep proposed, approved and effective name changes distinct.
- Report denominator, source vintage, missing rows, inaccessible exports and duplicate counts separately.
- Do not call the catalogue's approximate volume a completed issuer count.
- Do not mark a company as listed, delisted or a security as successor based on company-master status alone.

## 5. Source limitations and next verification

The catalogue establishes dataset names, descriptions, classifications and approximate volumes. It does not by itself establish that the current portal export is complete, its update frequency, historical backfill depth, row-level schema, or whether every historical CIN/name event is represented. These must be tested against downloaded metadata and primary issuer records.

The CDM Company Master page exposes filters and a CAPTCHA-protected export control. VARTA should use only permitted manual/public export or an officially documented API; no CAPTCHA circumvention is proposed.

**Next action:** obtain and hash a permitted CAT-1 export and metadata, inspect its actual columns and vintage, then build a CIN-keyed import/validation adapter with synthetic fixtures before integrating any production batch.
