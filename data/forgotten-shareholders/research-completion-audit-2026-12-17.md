# VARTA Forgotten Shareholders — Evidence and Completion Audit

**Audit date:** 17 December 2026  
**Repository:** `ashubagri/Varta`  
**Scope:** Review of the live repository's public project description, Forgotten Shareholders page, platform checkpoint, issuer-verification register, issuer-identity evidence register and official-data access register.

## Executive finding

The project is **not complete** as a national issuer-history or IEPF research database. The public interface and several research tools exist, but the source-backed records remain a starter cohort and workqueues. A dashboard row, candidate CIN, similar company name, exchange event, or missing search result is not proof of legal continuity, IEPF transfer, shareholder ownership or recovery entitlement.

This audit deliberately does not convert pending work into completed work.

## Evidence-backed repository snapshot

| Workstream | Current repository statement | Audit interpretation |
|---|---:|---|
| Historical SEBI starter cohort | 70 company names | A bounded discovery cohort, not the national issuer universe. |
| Annual-report review queue | 350 issuer-year rows | 10 marked reviewed; 5 marked restricted/login-or-paid-access; 335 not yet checked. Thus 340 are not reviewed. |
| IEPF form workqueue | 140 rows (70 issuers × IEPF-2 and IEPF-4) | Workqueue rows are not proof that MCA filings were found or checked. |
| Issuer-level IEPF disclosures | 4 separately indexed public disclosures | These do not establish the full filing history or holder-level transfer records. |
| Corporate-action register | 4 rows | A small evidence set, not a complete event chain. |
| Issuer dividend disclosures | 17 rows | A limited disclosure sample; no inference of payment or non-payment without the relevant evidence. |
| Company-name/successor events | 2 leads | Leads only; do not establish successor-security continuity unless the underlying documents do. |
| Exchange delisting/status-correction register | 153 event records | A documented subset, not a complete historical BSE/NSE universe. |

The above counts are transcribed from the repository's published page and its linked research registers as reviewed on this audit date. They are not independently re-counted from every underlying row in this pass.

## Material data-quality controls

1. **Identity before joining:** exact legal name, CIN and dated name-change evidence must be reconciled before linking an issuer to an exchange security, ISIN, RTA, annual report, dividend, IEPF disclosure or successor.
2. **Do not resolve identifier conflicts by guess:** the issuer register records an unresolved L/U CIN-prefix conflict for ACME SPINNERS. Keep the conflicting identifiers visible and do not link security or claim records until primary records resolve it.
3. **Do not merge near-name entities:** the ADITYA/ADITHYA ALKALOIDS records explicitly distinguish the historical notice issuer from a similarly named private-company candidate. No CIN or successor crosswalk should be inferred from spelling or incorporation-era proximity.
4. **Separate legal status from exchange status:** incorporation, public/private status, listing, suspension, compulsory delisting, strike-off, liquidation and restoration are different events requiring their own dated primary evidence.
5. **Separate issuer disclosures from personal claim data:** no investor names, PAN/Aadhaar, folio, DP identifiers, addresses, bank details or certificate images belong in the public VARTA database.
6. **Do not infer absence:** an inaccessible portal, CAPTCHA, login wall, paid document, empty search result or missing CSV row means the evidence is unavailable in that retrieval—not that the record or entitlement does not exist.

## Official data access boundary

The repository's official-data access register records the November 2026 MCA data framework as classifying the IEPF-2 corporate-entity/compliance master and IEPF-4 investor/share-transaction details as **Restricted Access CAT-3**. In particular, IEPF-4 includes investor-level personal identifiers and holding details. VARTA must not attempt to bulk-ingest or republish those restricted records.

The same register identifies the MCA Company Master and name/status-change datasets as Open Access CAT-1, subject to obtaining and validating the actual lawful resource. The OGD catalogue/resource checks recorded on 15 December 2026 did not capture a successful raw download or API response; the resource's displayed catalogue update date must not be confused with the older underlying data coverage stated in that register. The registered OGD API key is not evidence that a sync has succeeded.

## Work required before any "complete" claim

### A. National issuer backbone
- Obtain the actual current lawful OGD/MCA company-master resource and preserve the raw file, retrieval timestamp, resource metadata, checksum and licence/terms.
- Validate schema, row counts, CIN uniqueness, duplicate names, nulls, status/date fields and update vintage.
- Import in restartable batches with checkpoints; reconcile name-change/status events by CIN and effective date.
- Publish source vintage and coverage denominator. Do not label a 2023-vintage resource as current 2026 master data.

### B. 70-company historical cohort
- For every cohort member, resolve exact legal entity, CIN and registered-name history from primary MCA/government records.
- Retrieve original BSE/NSE admission, security-code, ISIN, suspension and delisting evidence where applicable.
- Preserve conflicts and unresolved identities; do not force a match to reach 70/70.
- Verify successor/security continuity only from dated scheme, exchange, issuer and depository evidence.

### C. Annual reports and IEPF
- Review each available annual report against a defined issuer-year checklist; record the actual report URL, publication date, financial year, retrieval date, relevant pages, IEPF/unpaid-dividend statements and reviewer outcome.
- Mark inaccessible or paid/restricted records with the precise access limitation and attempted source; never count them as reviewed.
- Treat IEPF-2/IEPF-4 workqueue entries as discovery tasks only. Verify public issuer-level statements from annual reports, exchange filings, issuer/RTA notices and official public disclosures.
- Never claim to have accessed restricted investor-level MCA filing data.

### D. Corporate actions, dividends and RTA
- Capture each event with issuer identity, security/ISIN, announcement date, effective date, ratio/terms, source document and page.
- Reconcile event chains and successor securities before calculating adjusted quantities.
- Keep dividend declaration, record-date eligibility, payment, unpaid/unclaimed status and IEPF transfer as separate states.
- Verify current RTA and nodal-officer contacts on official issuer/RTA sources and record the date checked.

### E. Release and automation gates
- Run deterministic schema, duplicate, referential-integrity, source-URL and stale-data checks on every data refresh.
- Keep raw source snapshots immutable; log parser version, row counts, errors and checksums.
- Add scheduled refresh only for sources whose terms permit it; record successful run timestamps and failure states.
- Run GitHub Actions tests and verify the deployed GitHub Pages URLs after each production change.
- Display denominator-based progress and last-verified dates; never use an empty or unreviewed row to imply a clean result.

## Completion rule

The project may be described as complete only when the declared universe and its denominator are explicit, each in-scope record has a source-backed outcome (including an honest unresolved/access-limited state), data-quality checks pass, and the live site reflects the same verified snapshot. Until then, use **"in progress — evidence coverage limited"**, not "complete".

## Primary and official references already recorded in the repository

- MCA Company Master Data catalogue: https://data.gov.in/catalog/company-master-data
- MCA RoC-wise Company Master resource: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
- MCA Corporate Data Management portal: https://www.mcacdm.nic.in/company-master-details
- MCA data framework PDF (November 2026): https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf
- MCA IEPF services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
- SEBI 14 September 1999 public notice: https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
- NSE corporate filings: https://www.nseindia.com/companies-listing/corporate-filings-announcements
- BSE corporate announcements: https://www.bseindia.com/corporates/ann.html

**Audit limitation:** This is a repository-state and evidence-governance audit, not a completed review of all 350 annual reports, 140 IEPF workqueue rows, 70 historical issuers or every historical security/corporate-action record.
