# MCA open issuer-identity and corporate-action datasets: integration specification

**Research/retrieval date:** 2026-12-20  
**Primary source:** Ministry of Corporate Affairs, Corporate Data Management Portal, *Data Framework Datasets for upload*, catalogue dated 2026-11-20.  
**Catalogue URL:** https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf  
**Company Master portal:** https://www.mcacdm.nic.in/company-master-details  
**Evidence status:** verified for catalogue descriptions, classifications and catalogue counts only. Downloadable row-level coverage, completeness and update cadence remain not checked.

## 1. Relevant catalogue findings

| Dataset | Catalogue page | Access classification | Catalogue count | VARTA use and limitation |
|---|---:|---|---:|---|
| Company Master Dataset | 2 | CAT-1 Open | 5,825,126 | CIN-keyed legal-entity baseline; catalogue volume is not a verified VARTA or listed-issuer count |
| Name Reservation & Name Change Dataset | 3 | CAT-1 Open | 3,047,988 | Candidate name events linked by CIN; proposed, approved and effective states must remain distinct |
| Registered Office & Address Movement Dataset | 3 | CAT-1 Open | 1,931,154 | Do not ingest personal contact details; use only permitted company-level jurisdictional fields if needed |
| Company Conversion / Status Change Dataset | 3 | CAT-1 Open | 58,005 | Legal form/status chronology; not proof of exchange lifecycle |
| Share Capital Alteration Dataset | 3 | CAT-1 Open | 12,872,454 | Issuer-level capital changes can support corporate-action discovery; individual allotment evidence and holder entitlement still require separate proof |
| Securities Allotment Dataset | 3 | CAT-3 Restricted | 6,168,956 | Do not ingest restricted allottee-level rows |
| Shareholding & Members Dataset | 3 | CAT-3 Restricted | 10,739,821 | Do not ingest member/investor-level rows |
| Merger / Amalgamation / Arrangement Dataset | 5 | CAT-2 Registered | 614,699 | Obtain only through authorised registered access; verify scheme/order and effective date against primary documents |
| IEPF-1, IEPF-2, IEPF-4, IEPF-5 datasets | 1 | CAT-3 Restricted | Catalogue counts vary by dataset | No restricted investor-wise ingestion or public indexing |

Counts are catalogue-reported volumes, not unique companies, downloadable record counts, historical coverage, listed issuers or VARTA completion metrics.

## 2. Lawful integration plan

1. Obtain CAT-1 datasets only through the CDM portal's permitted public export or documented API and applicable terms. The Company Master portal exposes CAPTCHA-protected export controls; do not bypass CAPTCHA or assume a listed dataset is available through an unrestricted API.
2. Treat CAT-2 merger/arrangement material as registered-access data, not open data. Do not scrape or redistribute it. Use public primary scheme documents and exchange/issuer notices where accessible.
3. Hash each permitted source file and record title, catalogue date, retrieval timestamp, source vintage, row count and schema before processing.
4. Keep raw source files outside the public personal-data repository unless the licence and privacy review explicitly permit publication. Publish only minimal issuer-level outputs that are lawful to disclose.
5. Normalize CIN as the legal-entity key; preserve every source name and dated event. Never merge on name similarity alone.
6. Keep company identity, security identity and holder entitlement as three distinct evidence layers.
7. Reconcile issuer names and capital events against primary MCA, issuer, exchange, scheme, depository or RTA documents. Preserve conflicts rather than silently choosing a value.
8. Keep restricted IEPF investor-level data out of public ingestion. Public issuer-level filings may be indexed only where lawfully accessible and with provenance.

## 3. CIN/name-event adapter contract

Minimum input columns: `cin`, `company_name`, `event_type`, `event_date`. Optional provenance is supplied as run metadata.

Allowed event types:
- `current_master_observation`
- `proposed_name`
- `approved_name_change`
- `effective_name_change`
- `status_change`

A proposal is never promoted to an effective legal name. An effective name event requires an explicit parseable effective date. Multiple effective names for one CIN/date are flagged as a conflict; the adapter does not select a winner.

The normalizer emits only allowlisted issuer-level fields and source provenance. It must not pass through PAN, director/signatory names, addresses, phone/email, folio, demat or investor fields that may occur in broader exports.

## 4. Quality gates

- Missing/invalid CIN: retain unresolved row, never fabricate a join key.
- Invalid event type/date: preserve raw input and mark unresolved.
- Proposed/approved/effective name states: remain separate.
- Duplicate source rows: retain source row and hash; report duplicates rather than silently discarding provenance.
- Conflicting effective names for one CIN/date: assign a conflict group and require primary evidence.
- Company status does not establish listed/delisted/suspended/restored status.
- Company identity or capital alteration does not establish ISIN succession or shareholder allotment.
- Calculated entitlement is not proof of actual allotment.
- Report source vintage, missing rows, inaccessible data, duplicates and unresolved records separately.

## 5. Official references

- MCA CDM dataset catalogue, 2026-11-20, pages 1–5: https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf
- MCA CDM Company Master portal, retrieved 2026-12-20: https://www.mcacdm.nic.in/company-master-details
- MCA IEPF related services, retrieved 2026-12-20: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
- MCA IEPF claimant FAQ, retrieved 2026-12-20: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website/iepf-5-Claimant.html

The MCA FAQ says separate IEPF-5 SRNs are required for separate companies in amalgamation/demerger cases. This reinforces the need to keep issuer identity and authority routing company-specific. It does not establish any particular claimant's entitlement.

**Current status:** catalogue research and synthetic adapter only. No new CAT-1 export was ingested; no restricted dataset was accessed. National historical issuer coverage remains incomplete.
