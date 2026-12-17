# VARTA Forgotten Shareholders — Evidence and Completion Audit

**Audit date:** 17 December 2026  
**Repository:** https://github.com/ashubagri/Varta  
**Scope:** 70-name SEBI starter cohort, separate CSE notice research population, issuer/security history, annual-report and IEPF queues, and shareholder wealth-history / claim-roadmap workflow.

> **Executive finding: NOT COMPLETE.** The dashboard and research tools exist, but national issuer coverage and the source-backed research queues remain incomplete. This audit reports the actual register status and does not turn missing, inaccessible or unresolved evidence into a positive or negative legal finding.

## 1. Recomputed workqueue status

The following counts were recomputed from the current default-branch CSV files on 17-Dec-2026.

| Workstream | Current denominator | Recorded status | Remaining |
|---|---:|---|---:|
| Annual reports | 350 issuer × FY rows (FY2021-22 to FY2025-26) | 14 reviewed; 5 restricted/login-or-paid; 331 not yet checked | 336 not reviewed |
| IEPF-2 / IEPF-4 | 140 issuer × form rows | 140 “Not verified; no issuer-specific original filing captured” | 140 unverified |
| Issuer verification | 123 register rows | Mixed primary evidence, secondary leads, conflicts and unresolved identity/security links | Reconcile the original 70-company cohort; do not equate row count with verified companies |
| Issuer-level IEPF evidence | Separate evidence register | Public issuer/annual-report disclosures and notices are recorded separately from the original-form queue | Verify source/version and never mislabel an annual-report statement as an original MCA form |
| Corporate actions, dividend and successor links | Dedicated registers | Limited issuer/event records; not a complete national chronology | Complete source-backed events and predecessor/successor reconciliation issuer by issuer |

**Annual-report arithmetic:** 350 = 14 reviewed + 5 access-restricted + 331 not yet checked. The 14 reviewed rows comprise five financial years for Charms Industries, five for Interactive Financial Services, three for Front Line Financial Services (FY2022-23 to FY2024-25), and one for Gujarat Winding Systems (FY2024-25; formerly Hi-Tech Winding Systems). The five restricted rows are not reviewed reports and are not “no filing” findings.

**IEPF arithmetic:** 140 rows are a research queue, not 140 completed checks. None currently records an issuer-specific original MCA IEPF-2/IEPF-4 filing captured in `iepf-issuer-filing-index.csv`. Separate annual-report statements and issuer notices remain useful public evidence but do not prove the original MCA form filing history.

The two principal queues total 490 checks (350 + 140), not 490 completed reviews.

## 2A. Incremental primary annual-report review — Front Line Financial Services (VFS-0021)\n\nThree additional issuer annual reports were opened and reviewed on 17-Dec-2026, then reflected in `issuer-year-coverage.csv`, `iepf-public-disclosures.csv`, `issuer-dividend-disclosures.csv` and `issuer-rta-evidence.csv`:\n\n| Financial year | Annual-report source | Key reviewed evidence |\n|---|---|---|\n| FY2022-23 | https://dev.frontlinefsl.com/wp-content/uploads/2025/02/Annual_Report_2022-23.pdf | Issuer report submitted to BSE 05-Sep-2023; CIN L65910GJ1991PLC016289; Link in Time named as RTA; no dividend recommended; Section 125(2) described as not applicable because no dividend was declared and paid in the prior year. |\n| FY2023-24 | https://frontlinefsl.com/wp-content/uploads/2025/02/Annual_Report_2023-24.pdf | Issuer report submitted 09-Oct-2024; board approval 30-Aug-2024; Link in Time named as RTA; no dividend recommended; Section 125(2) wording recorded. Secretarial audit reports BSE trading suspended during that audit period. |\n| FY2024-25 | https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/04092025/4e5206a4-c02f-4b6d-ad71-749963e05a21.pdf | Issuer submission dated 04-Sep-2025; MUFG Intime (formerly Link in Time) named as RTA; no dividend recommended; Section 125(2) wording recorded. Secretarial audit reports BSE trading suspended during that audit period. |\n\nThese are period-specific issuer disclosures. The BSE suspension observations are not a current exchange-status determination. The RTA observations do not establish appointment start/end dates or a current mandate. The reports do not prove that no historic IEPF filing or transfer ever occurred. Original MCA IEPF-2/IEPF-4 filing history remains unverified.\n\nThe annual-report queue now reconciles as 350 = 14 reviewed + 5 access-restricted + 331 not yet checked.\n\n## 2B. Incremental primary annual-report review — Gujarat Winding Systems (VFS-0027)\n\nThe FY2024-25 annual report was reviewed on 17-Dec-2026 and added to `issuer-year-coverage.csv`, `iepf-public-disclosures.csv`, `issuer-dividend-disclosures.csv` and `issuer-rta-evidence.csv`. Source: https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/22082025/5a39dd62-7fe6-455d-8e96-277ee99af3b5.pdf (issuer-filed annual report submitted to BSE 22-Aug-2025; third-party mirror hosts the document).\n\nThe report identifies Gujarat Winding Systems Limited as formerly Hi-Tech Winding Systems Limited, CIN L22122GJ1988PLC010503, BSE scrip 541627; it records a special-resolution name change dated 26-Dec-2024. It names Skyline Financial Services Private Limited as the report-period RTA, says no dividend was recommended for FY2024-25, and says Section 125(2) did not apply because no dividend was declared and paid in the preceding year. The searchable report contains no IEPF or suspense-account text; this absence is not proof of no filing or no unclaimed shares. The secretarial audit states that no delisting/proposed delisting occurred during FY2024-25; this is a historical-period statement, not current status. The original MCA IEPF-2/IEPF-4 filing history remains unverified.\n\nThe annual-report queue now reconciles as 350 = 14 reviewed + 5 access-restricted + 331 not yet checked.\n\n## 2. Evidence classes and mandatory interpretation

- **Original MCA filing:** use only when an issuer/form/period filing record or original official document has actually been captured and reviewed.
- **Issuer disclosure:** an annual report, unclaimed-dividend notice, suspense-account notice or issuer website statement supports only the statement and period it expressly covers. It is not automatically an IEPF-2/4 filing.
- **Exchange record:** a BSE/NSE notice establishes only the issuer/security/event and legal effect it identifies. A historic notice naming a company does not by itself prove BSE/NSE admission.
- **MCA identity:** an exact name, CIN and dated name-change/legal-continuity evidence are required before joining a historic issuer to a present entity. Conflicting CIN prefixes and similar names remain separate until primary evidence resolves them.
- **Depository/security link:** NSDL/CDSL/ISIN observations are leads unless issuer identity, operative corporate action, allotment implementation and exchange/depository evidence support the chain.
- **Corporate action:** distinguish announcement, approval, operative order, effective date and implementation. Rights entitlement is not allotment; do not add rights shares without subscription/allotment evidence.
- **Dividend:** declaration, record-date eligibility, payment, unpaid/unclaimed status and IEPF transfer are separate states. A due date or aggregate disclosure is not proof that a transfer or payment occurred.
- **Calculated / confirmed / recovered:** arithmetic, issuer/depository/IEPFA confirmation, and actual credit/payment/recovery must remain separate labels.

## 3. Known unresolved identity and security risks

The current issuer register includes unresolved or provisional crosswalks. Examples that must remain visibly unresolved until primary evidence is obtained:

- **ACME SPINNERS:** the historical MCA-hosted name list and secondary MCA-derived sources conflict on the L/U CIN prefix. This is material to legal/listing identity; do not choose a prefix or attach an exchange security by assumption.
- **ADITYA ALKALOIDS:** historical records name ADITYA ALKALOIDS LTD, while a similarly named ADITHYA ALKALOIDS PVT LTD candidate appears in secondary sources. No legal continuity should be inferred from spelling or incorporation-era proximity.
- **ALPS MOTOR FINANCE:** the register records conflicting ISIN observations (IN8729P01021 and INE729P01022). Do not merge them until NSDL/CDSL and BSE primary security histories reconcile the identifiers.

These examples are not the only open identity/security questions. A populated evidence row is not a verified company identity or a holder-level match.

## 4. MCA / IEPF access boundary

The repository's November 2026 MCA data-framework assessment classifies the underlying IEPF-2 corporate-entity/compliance dataset and IEPF-4 share-transaction dataset as restricted access (CAT-3). IEPF-4 includes investor-level data. This is a dataset-level access boundary, not an issuer-by-issuer determination that a form was or was not filed.

MCA public-document access may require authentication and/or payment. The OGD Company Master Data API is an identity-candidate source, not an annual-report archive or proof of IEPF filing history. A generated API key does not prove a successful data sync. The previous repository audit records that the OGD raw resource download/API response had not yet been captured; preserve that blocker until an actual response, timestamp, checksum, schema and data vintage are validated.

Do not bypass CAPTCHA, login, payment, rate limits or access restrictions. Do not ingest or publish investor-wise IEPF attachments or personal identifiers.

## 5. Required execution order — finish the existing scope before adding features

### P0 — reconcile the 70 original SEBI cohort identities
For each VFS-0001 to VFS-0070:
1. Obtain current and historical MCA master/CIN/name-change evidence.
2. Establish the exact legal entity and relevant-period legal status.
3. Retrieve original BSE/NSE or other relevant exchange admission, security-code, ISIN, suspension, delisting/revocation and corporate-action evidence where applicable.
4. Check NSDL/CDSL issuer/ISIN lifecycle evidence where lawfully available.
5. Identify the issuer/RTA and any successor only from primary evidence.
6. Record conflicts and unresolved cases explicitly. Do not force 70/70 matches.

### P1 — complete the 335 unchecked annual-report rows
Work in issuer batches after identity gating. For every issuer/FY:
- Search the relevant official exchange annual-report archive and issuer investor-relations archive.
- Where appropriate, record MCA AOC-4/AOC-4 XBRL/public-document access separately; do not treat XBRL as a substitute for reading the full annual report.
- Open the actual report and review board report, auditor report, financial statements, dividend, IEPF, suspense-account, corporate-action and RTA sections.
- Record document title, FY, source URL, publication/filing date where visible, review date, exact page references and concise finding.
- If inaccessible, record the exact portal/access limitation and attempted source. Do not count it as reviewed.
- Keep the five restricted rows blocked until lawful access is available.

### P2 — resolve the 140 IEPF-2 / IEPF-4 workqueue rows
For each issuer/form:
- Complete CIN/legal-identity gating first.
- Search issuer and exchange annual reports, dated public notices, unclaimed-dividend/suspense-account disclosures and official public IEPF references.
- Capture only public issuer-level aggregates and source metadata.
- Mark original MCA form history “verified” only after the original official filing record/document is actually captured.
- Otherwise retain “Portal access required / filing not independently verified” or “Identity unresolved”. Never mark “Not filed” from an empty search.

### P3 — complete successor-security and corporate-action chains
For each event/link, capture issuer identity, predecessor/successor security, ISIN, event/approval/effective dates, operative scheme/order, ratio/consideration, fractional/cash terms, allotment implementation, and primary issuer/exchange/depository sources. Keep each demerger branch separate. Unresolved links must not feed confirmed calculator quantities or claim roadmaps.

### P4 — issuer/RTA, dividend and route verification
Verify current RTA and IEPF nodal officer from issuer/exchange primary sources, with as-of date. Record dividend declaration, record-date eligibility, payment evidence, unclaimed state and IEPF transfer as distinct records. Never invent a recipient, address, deadline or recovery outcome.

### P5 — tests, live deployment and acceptance
After research updates:
- Validate CSV schemas, row counts, duplicate keys, foreign keys, source URLs and status vocabulary.
- Keep raw source snapshots immutable and log retrieval date, parser version, checksum, row counts and errors.
- Reconcile dashboard counters to the registers and denominators.
- Run repository tests and GitHub Actions; verify the Pages deployment and live URLs for the exact commit.
- Complete manual keyboard/accessibility, mobile, privacy/network and browser-local data reset/close checks.
- Treat successful CI/deployment as delivery validation only, not research completion.

## 6. Privacy and commercial boundaries

The public database contains issuer/corporate evidence only. Never commit holder names, family details, folios, PAN/Aadhaar, DP/client IDs, addresses, bank details, signatures, OTPs, passwords or certificate images. Private worksheet data must remain browser-local unless a separately reviewed lawful, consented and secure architecture is approved.

Core issuer research, official links, calculators, claim guidance, draft letters and follow-up checklists remain free. No percentage-of-recovery commission, guaranteed recovery, paid access to MCA/IEPFA or handling of investor proceeds.

## 7. Repository source registers

- `issuer-year-coverage.csv` — annual-report and issuer-period coverage (350 rows).
- `iepf-issuer-filing-index.csv` — IEPF-2/IEPF-4 issuer/form queue (140 rows).
- `issuer-iepfevidence-register.csv` — separately recorded issuer-level public IEPF-related evidence.
- `issuer-identity-evidence.csv` — identity leads, evidence and unresolved crosswalks.
- `issuer-verification-register.csv` — issuer-level verification status and next actions (123 rows).
- `ANNUAL-REPORT-IEPF-REVIEW-PROTOCOL.md` — review requirements and controlled status vocabulary.
- `shareholder-wealth-history-and-action-roadmap.md` — product requirements and release gates.

## 8. Official starting points

- MCA Company Master Data catalogue: https://www.data.gov.in/catalog/company-master-data
- MCA Company Master Details: https://www.mcacdm.nic.in/company-master-details.php
- MCA portal: https://www.mca.gov.in/
- MCA IEPF services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
- NSE annual reports: https://www.nseindia.in/companies-listing/corporate-filings-annual-reports
- BSE corporate announcements: https://www.bseindia.com/corporates/ann.html
- SEBI: https://www.sebi.gov.in/
- NSDL: https://nsdl.co.in/
- CDSL: https://www.cdslindia.com/

## Completion rule

Do not label the project nationally complete, the 490 checks complete, an IEPF filing verified, a successor security confirmed, or a shareholder claim recoverable until the relevant primary evidence, data-quality checks and live acceptance tests are recorded. Until then the accurate status is **in progress — evidence coverage limited**.

**Audit limitation:** this is a repository-state and register-count audit. It is not a substitute for the 340 outstanding annual-report reviews, 140 original IEPF filing checks, issuer identity reconciliation, or complete successor-security research.


## Live-register recount correction — 17 December 2026

A direct parse of the current default-branch `issuer-year-coverage.csv` and `iepf-issuer-filing-index.csv` corrects earlier status arithmetic in this file. The live annual-report register contains 350 data rows across 70 issuers and five financial years. Exact status counts are:

| Live annual-report status | Rows |
|---|---:|
| Reviewed — official issuer annual report; dividend, IEPF wording, listing and RTA sections reviewed | 5 |
| Reviewed — official issuer annual report; IEPF, dividend, listing and RTA sections reviewed | 4 |
| Reviewed — official annual report; IEPF disclosure extracted | 4 |
| Restricted / login or paid access required | 5 |
| Not yet checked | 331 |
| **Total** | **350** |

Thus **14/350 reports are marked reviewed**, **5/350 are access-restricted**, and **331/350 are not yet checked**. The 14 reviewed rows are Charms Industries Ltd. (five FYs, FY2021-22 to FY2025-26), Front Line Financial Services Ltd. (three FYs, FY2022-23 to FY2024-25), Gujarat Winding Systems Ltd. (one FY, FY2024-25; formerly Hi-Tech Winding Systems Ltd.), and Interactive Financial Services Ltd. (five FYs, FY2021-22 to FY2025-26). The five restricted rows are not reviews. Annual-report disclosures do not prove original MCA IEPF filings.

The live IEPF issuer/form register contains 140 rows: 70 IEPF-2 and 70 IEPF-4. All 140 currently have `issuer_filing_status` = “Not verified; no issuer-specific original filing captured”. No original issuer-specific MCA IEPF-2/IEPF-4 filing record is verified in this register. Public annual-report disclosures and issuer notices remain separate evidence classes. The official MCA public IEPF-2 nodal-officer search is a separate issuer-level research route; it must be queried and recorded individually, with identity gating and the portal's CAPTCHA/access controls respected. No IEPF-2 search result is inferred from this methodology note.

**Correct arithmetic:** 14 reviewed + 5 restricted + 331 not yet checked = 350. The 140-row original-form queue is separate; the two queues represent 490 planned checks, not 490 completed reviews. This recount is a status audit, not a new review of the 336 non-reviewed annual-report rows and not a new capture of original IEPF filings. No missing report or filing is interpreted as “not filed”, zero unclaimed shares or no entitlement.


## 7. IEPF-2 public-search route clarification — 17 December 2026

The Supreme Court judgment *Sucheta Dalal v. Union of India & Ors.*, W.P. (C) 185/2022, 2026 INSC 1282, paragraph 14 (PDF page 12), records that MCA21 provides a publicly accessible search facility for company-filed IEPF-2 information, including unclaimed/unpaid amounts and nodal-officer particulars. This clarifies the distinction between the CAT-3 classification of the underlying MCA dataset and the public search service. The 70 IEPF-2 checks should be executed issuer-by-issuer after CIN/identity verification. The existing 140-row IEPF-2/IEPF-4 queue remains unverified until those individual results are captured; IEPF-4 investor-wise data remains restricted and must not be ingested. This source update does not itself verify any issuer filing. See [IEPF-2 public-search evidence and field protocol](iepf-2-public-search-update-2026-12-17.md).

Primary judgment: https://api.sci.gov.in/supremecourt/2022/6954/6954_2022_2_1501_76485_Judgement_27-Nov-2026.pdf#page=12.


## 2B. Incremental primary annual-report review — Hi-Tech Winding Systems / Gujarat Winding Systems (VFS-0027)

One additional issuer annual report was opened and reviewed on 17-Dec-2026 and recorded in `issuer-year-coverage.csv`:

| Financial year | Annual-report source | Key reviewed evidence |
|---|---|---|
| FY2024-25 | https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/22082025/5a39dd62-7fe6-455d-8e96-277ee99af3b5.pdf | BSE-filed report submitted 22-Aug-2025; scrip 541627; CIN L22122GJ1988PLC010503; report identifies Gujarat Winding Systems Limited (formerly Hi-Tech Winding Systems Limited) and records the name change via special resolution 26-Dec-2024; Skyline Financial Services named as RTA; no dividend recommended; Section 125(2) statement recorded; secretarial audit says no delisting or proposed delisting during FY2024-25. |

This review is period-specific. The report's Section 125(2) wording and absence of IEPF/suspense strings in searchable text do not prove that no historic IEPF filing or transfer exists. The RTA mention does not establish appointment start/end dates or a current mandate. The original MCA IEPF-2/IEPF-4 filing history remains unverified.

The recomputed annual-report queue now reconciles as 350 = 14 reviewed + 5 access-restricted + 331 not yet checked; 336 rows are not reviewed.

## Current-main recount and automation failure correction — 17 December 2026, 18:37 IST

This section supersedes earlier inconsistent recounts in this audit. Counts were recomputed directly from the current main-branch CSV files after the latest research commits.

| Register | Current data rows | Meaning |
|---|---:|---|
| Annual-report coverage | 350 | 14 reviewed; 5 access-restricted; 331 not yet checked; 336 not reviewed |
| Original IEPF-2 / IEPF-4 issuer/form queue | 140 | 70 issuers × 2 forms; all 140 remain unverified for issuer-specific original MCA filing history |
| Public issuer-level IEPF disclosures | 8 | Separate issuer/public disclosures; not original MCA form confirmations |
| Issuer verification register | 123 | Evidence observations; not 123 verified issuers |
| Historical listing evidence | 63 | Exchange/listing observations; not all establish continuous security identity |
| Issuer security history | 99 | Security identifier observations; not all are confirmed successor links |
| Issuer identity evidence | 103 | Evidence observations; not a count of unique verified companies |
| Company history events | 31 | Event rows with event-specific evidence status |
| CSE notice research cohort | 217 | Separate CSE notice population; do not add to the 70-name SEBI cohort |

Annual-report arithmetic: 350 = 14 reviewed + 5 access-restricted + 331 not yet checked. The 14 reviewed periods comprise Charms Industries (5), Interactive Financial Services (5), Front Line Financial Services (3), and Gujarat Winding Systems (1). The restricted rows are not reviews. The 140 original-form IEPF rows remain unverified; no empty search or annual-report wording has been converted into a not-filed finding.

### Latest OGD sync attempt — failed, not a successful import

GitHub Actions run 50029422833, attempt 2, completed with failure. Authenticated preflight passed. The importer step did not complete successfully; its runner-local output reported 7 issuer rows processed, 17 candidate rows written, and 3 API-error rows (0 exact-name, 9 alias-variant, 8 no-match). The subsequent checkpoint commit failed during `git pull --rebase` because main advanced and both `ogd-company-master-candidates.csv` and `ogd-sync-status.json` had content conflicts. Those runner-local candidate rows were not pushed to main. The repository's candidate file therefore remains the earlier 60-row partial checkpoint; no successful full OGD sync is recorded.

The current `ogd-sync-status.json` now records the failure and distinguishes the uncommitted runner-local attempt from the 60-row checkpoint still present in the repository. The 60 candidates are not verified legal identities and are not a nationwide issuer import.

### Incremental identity work — VFS-0029 Ichalkaranji Soya

Added a separate primary MCA identity-evidence row and a dated research note for ICHALKARANJI SOYA LTD. MCA's 1991 registration list identifies ICHALKARANJI SOYA LIMITED, CIN U15142MH1991PLC061259, incorporated 16-Apr-1991. SEBI's ISIN directory separately lists the exact issuer name with equity ISIN INE436001015 marked ACTIVE; SEBI's 1999 notice corroborates the historical notice-name. This does not prove that reported BSE scrip 531315 is the same security as the ISIN, current exchange trading, current legal status, IEPF filing history or holder entitlement. No annual-report row or original IEPF form was marked complete.

### Release status

The latest changes triggered new site-check, Pages deployment and GitLab mirror runs. At the time of this recount those runs were queued/pending; do not report the latest commit as CI-passed, deployed or mirror-verified until their results are inspected. CI/deployment success would validate delivery, not national research completeness.

**Accurate project status: IN PROGRESS — evidence coverage limited.** The platform features and workflows are substantially present, but the 336 non-reviewed annual-report rows, 140 unverified original IEPF filing rows, remaining identity/security/lifecycle gaps and live acceptance checks prevent a claim of end-to-end national completion.
