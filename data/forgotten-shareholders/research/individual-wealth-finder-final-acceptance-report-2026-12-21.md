# VARTA Individual Wealth Finder — final acceptance report

**Audit date:** 21 December 2026 (IST)  
**Audited code/data baseline:** `0589518f4685e08daa7021934f2deff49482014a`  
**Repository:** https://github.com/ashubagri/Varta  
**Decision:** **Scope-limited technical acceptance; full requested acceptance withheld.**

## Executive decision

The exact-main Pages deployment and live browser journey now pass. The Finder is deployed as a privacy-preserving **public issuer-evidence discovery and official personal-verification guide**.

It is not, and must not be described as, an exhaustive nationwide personal-investor discovery service. It does not search private investor-wise IEPF attachments, physical folios held by issuers/RTAs, or private demat accounts. Holder name, name variants, father/husband name, former address and certificate clues are local notes only. The company clue is the only clue used to search public issuer-level CSVs. A public company-name result is not proof of a person's ownership, and no result is not proof that no holding exists.

The technical deployment/browser gate is passed. The requested overall completion gate remains **open** because row-level provenance is incomplete for part of the source snapshot, historical security continuity is not fully reconciled, and no external independent human privacy/false-positive/accessibility review has been obtained. The automated checks below are useful evidence but are not a substitute for that independent review.

## 1. Exact-main deployment and browser acceptance

Audited baseline SHA: `0589518f4685e08daa7021934f2deff49482014a`.

| Check | Result | Evidence |
|---|---|---|
| GitHub Pages deployment for exact SHA | **Passed** | [Pages run 50769982584](https://github.com/ashubagri/Varta/actions/runs/50769982584) |
| Finder live-browser acceptance for exact SHA | **Passed** | [Live acceptance run 50769984902](https://github.com/ashubagri/Varta/actions/runs/50769984902) |
| Site checks for exact SHA | **Passed** | [Site checks run 50769984722](https://github.com/ashubagri/Varta/actions/runs/50769984722) |
| GitLab mirror | **Passed** | [Mirror run 50769984815](https://github.com/ashubagri/Varta/actions/runs/50769984815) |

Live-browser test output confirms:
- Forgotten Shareholders → Individual Wealth Finder click-through.
- 390px mobile and 1366px desktop layout.
- Official links and English/Hindi/Marwari content.
- Synthetic personal-clue privacy: no personal clue in URL, browser storage, cookies or network requests.
- Clear/reset behaviour.

Site-check output confirms:
- 87 responsive page/viewport checks across 29 pages and 3 widths.
- Nine recovery-journey smoke checks.
- Finder privacy/failure-state browser checks passed, including 39 source-register loads, duplicate-name separation, unsafe-link rejection, partial-source failure, no-result, clear, keyboard and contrast checks.
- HTML/local-link validation and XML sitemap validation passed.

The skip-link test was corrected to reload the document before measuring the first Tab key, so it starts from a clean focus state rather than the last form control clicked. The final exact-main site check also passed all 168 Python evidence tests, 87 responsive page/viewport checks, nine recovery-journey smoke checks, and the Finder's 39-register privacy/failure-state browser checks.

Live entry points:
- https://ashubagri.github.io/Varta/individual-wealth-finder.html
- https://ashubagri.github.io/Varta/forgotten-shareholders.html

## 2. Audit of all 39 configured public registers

All 39 CSV files declared by the Finder were fetched from the audited GitHub main snapshot and parsed. The actual snapshot contains **2,837 non-empty data rows**:
- **2,746 issuer/evidence/candidate/workqueue rows** across 35 issuer-scoped registers.
- **91 metadata rows** across four metadata registers (regional exchange, national source coverage, official data access, and RTA provider directory).

This corrects the older 2,821-row figure in the 20-Dec report. The count is a mixed-record total, not a unique-issuer count, not a verified-identity count, and not a count of investor holdings or claims.

The “source links” column below counts populated values in the URL field configured for that register. It does not certify that the link is still live or that the linked source independently proves every field in the row. Across the 39 files, **2,299 rows** have a value in the configured direct-source URL field. **454 rows in registers that define a URL field have that field blank**; 13 of those have a URL in another column and 441 have no other URL recorded. A further **84 company-identity-aliases.csv rows have no configured direct-source URL field at all**, because that file is a candidate-alias register, not an evidence ledger. Thus 538 rows in total lack a populated configured direct-source URL, but 84 are not missing values in a configured field.

| # | Register | Rows | Configured source URL rows | Date / vintage field and observed range |
|---:|---|---:|---:|---|
| 1 | issuer-dividend-disclosures.csv | 46 | 46 | disclosure_date: 2022-08-26 to 2026-12-17 |
| 2 | iepf-public-disclosures.csv | 23 | 23 | publication_date: 2022-09-02 to 2026-12-17 |
| 3 | corporate-action-history.csv | 8 | 8 | effective_date: 2003-02-20 to 2026-12-11 |
| 4 | company-name-successor-events.csv | 12 | 12 | effective_date: 1983-02-07 to 2025-05-07; some source dates are stated as “not stated” or month/year only |
| 5 | company-history-events.csv | 33 | 33 | effective_date: 1994-10-24 to 2026-11-18 |
| 6 | company-identity-aliases.csv | 84 | 0 | No effective_date populated; candidate alias register, not a primary-source ledger |
| 7 | issuer-alias-evidence-register.csv | 14 | 14 | varta_reviewed_on: 2026-12-21; relationship_type is no longer treated as a date |
| 8 | issuer-identity-evidence.csv | 115 | 105 | No configured date field; row-level evidence status and next-verification notes are present |
| 9 | issuer-security-history.csv | 120 | 120 | effective_or_observed_date: 1937-04-21 to 2026-12-21 |
| 10 | historical-listing-evidence.csv | 63 | 63 | listing_or_admission_date: 1986-11-13 to 1997-03-02 |
| 11 | delisting-evidence-register.csv | 155 | 155 | reported_effective_date: year-only 2003 to 2026-11-17 |
| 12 | iepf-issuer-filing-index.csv | 164 | 164 | financial_year: 2025-26; workqueue period, not a retrieval date |
| 13 | issuer-iepfevidence-register.csv | 18 | 18 | public_evidence_date: 2021-10-22 to 2026-12-17 |
| 14 | issuer-year-coverage.csv | 352 | 16 | last_checked: 2026-12-12 to 2026-12-18 |
| 15 | issuer-rta-contact-directory.csv | 71 | 3 | checked_on: 2026-12-15 to 2026-12-18 |
| 16 | issuer-rta-contacts.csv | 5 | 4 | last_checked_date: 2018-12 to 2026-12-10 |
| 17 | issuer-rta-evidence.csv | 6 | 6 | source_date: 2023-09-05 to 2026-07-31 |
| 18 | issuer-verification-register.csv | 136 | 97 | No configured date field; identity assessments and next-verification fields vary |
| 19 | bse-2017-delisting-55.csv | 55 | 55 | effective_date: 2017-08-23 |
| 20 | bse-2023-compulsory-delisting-73.csv | 73 | 73 | effective_date: 2023-11-23 |
| 21 | bse-delisting-status-corrections.csv | 8 | 8 | effective_date: 2018-10-12 to 2026-09-09 |
| 22 | cse-2023-rule21b-delist.csv | 217 | 217 | notice_date: 2023-03-23 |
| 23 | cse-217-issuer-research-queue.csv | 217 | 217 | notice_date: 2023-03-23 |
| 24 | cse-217-ogd-company-master-candidates.csv | 228 | 228 | sync_observed_at_utc: 2026-12-18 13:14 to 18:46 UTC |
| 25 | nse-70-cohort-index-crosscheck-2026-12-11.csv | 70 | 70 | checked_on: 2026-12-11 |
| 26 | nse-delisting-committee-order-index.csv | 32 | 32 | committee_order_date: 2021-06-26 to 2026-10-09 |
| 27 | nse-delisting-committee-orders-2016-2018.csv | 74 | 74 | order_date: 2016-08-25 to 2018-05-18 |
| 28 | nse-delisting-committee-orders-2020.csv | 27 | 27 | order_date: 2020-02-07 to 2020-11-27 |
| 29 | nse-scheme-document-index-sample.csv | 20 | 20 | scheme_document_upload_date: 2026-02-02 to 2026-11-09 |
| 30 | sebi-capital-market-debarment-1999.csv | 49 | 49 | event_date: 1999-12-17 |
| 31 | sebi-debarred-companies-1999.csv | 49 | 49 | order_date: 1999-12-17 |
| 32 | sebi-vanishing-notice-1999.csv | 70 | 70 | notice_date: 1999-09-14 |
| 33 | ogd-company-master-candidates.csv | 70 | 70 | source_api_updated_at: 2026-10-13 |
| 34 | lok-sabha-2000-142-company-status-crosswalk.csv | 49 | 49 | answer_date: 2000-02-28 |
| 35 | lok-sabha-2000-not-traceable-24-crosswalk.csv | 13 | 13 | answer_date: 2000-07-27 |
| 36 | regional-exchange-register.csv | 24 | 24 | last_reviewed: 2026-12-13 |
| 37 | national-source-coverage-register.csv | 10 | 10 | No row-level date column; review/retrieval dates are described in notes |
| 38 | official-data-access-register.csv | 53 | 53 | reviewed_on: 2026-12-10 to 2026-12-20 |
| 39 | rta-directory.csv | 4 | 4 | No row-level review date field |

### Freshness conclusion

The files are present and parseable, but the table's date range is not equivalent to a live freshness guarantee. A `varta_reviewed_on` audit field dated 2026-12-21 was added to the alias-evidence, issuer-year, RTA-directory, identity-evidence, issuer-verification and RTA-contact registers. This records the current audit pass only; it does not mean an underlying annual report, RTA mandate or identity was newly verified. Many records are historical event dates by design (1999 SEBI notice, 2000 Lok Sabha records, old delisting notices). Some registers lack a proper retrieval/review date field, and some source rows have no direct URL. The OGD company-master candidate source has an underlying-data vintage limitation: the catalogue's 2026 update date must not be confused with the underlying company-data cutoff of 2023-11-03. The national coverage register itself records several sources as partial, not started, or linked without bulk extraction.

No nationwide issuer denominator is established. The 70-name SEBI cohort, 217-company CSE notice, 228 CSE/OGD candidate rows and 2,837 mixed records must not be added together as unique nationwide companies.

## 3. Historical company and successor-security reconciliation

The audited snapshot contains:
- 12 company-name/successor events.
- 33 company-history events.
- 14 issuer-alias evidence rows.
- 114 issuer/security history rows.
- 136 issuer verification records.

The evidence supports selected identity/name links, but it does not support a fully reconciled national security-lineage graph. Important open items include:

1. **Hi-Tech Winding Systems → Gujarat Winding Systems:** issuer filings identify the former name, CIN and BSE scrip; the available copy is hosted by a third party, not the original BSE archive. Legal name link remains issuer-declared; retrieve the original BSE notice and MCA name-change filing. No ISIN continuity is inferred.
2. **Suven Pharmaceuticals → Cohance Lifesciences:** primary 2025 issuer/exchange filings now establish the merger of unlisted Cohance into listed Suven effective 01-May-2025, listed issuer name change effective 07-May-2025, NSE/BSE name-symbol trading change effective 19-May-2025, BSE scrip 543064 unchanged and listed equity ISIN INE03QK01018 unchanged. The old SEBI offer statement reports Suven CIN L24299TG2018PLC128171; the current Cohance annual report reports CIN L24299MH2018PLC422236. The CIN/registered-office transition is now independently corroborated by the LEI record for 335800QWT92US4D7HR32, which retains Suven Pharmaceuticals Limited as previous legal name, records a legal-address change on 10-Feb-2025 18:30 UTC and name change on 06-May-2025 18:30 UTC, and identifies MCA as validation authority with FULLY_CORROBORATED status. The LEI history records the old CIN L24299TG2018PLC128171 changing to L24299MH2018PLC422236 on 11-Feb-2025. This materially corroborates the same-entity transition and reconciles the 07-May-2025 Indian name-change date, but a certified MCA INC-22/ROC transfer filing is still required to close the primary-document gate. Do not conflate the unlisted Cohance transferor with the surviving listed issuer.
3. **Indian Beverages → IB Infotech Enterprises:** corrected using SEBI's 2013 detailed public statement and SEBI's ISIN directory. Legal name change is effective 15-May-2000; CIN L30006MH1987PLC045529; active equity ISIN INE162901016; separate Demat ISIN field INE678B01013. The earlier record incorrectly assigned INE555201016 (which the same SEBI directory lists for IB Industries Ltd.) as the successor and treated the demat field as a predecessor ISIN. No predecessor ISIN is asserted.
4. **ACC:** primary SEBI 2017 and 2022 records agree that the name change to ACC Limited took effect 01-Sep-2006 and the 2022 filing confirms CIN L26940MH1936PLC002515, BSE 500410, NSE ACC and ISIN INE012A01025. The primary records conflict on the former name: The Associated Cement Companies Limited (2017) versus ACC Cements Limited (2022). The prior VARTA CIN L26940GJ1936PLC149771 was incorrect and has been corrected across active identity/security registers. Certified ROC incorporation/name history is still needed to resolve the former-name discrepancy.
5. **Birla Jute → Birla Corporation:** issuer history and an ROC certificate support the name chronology; no old/new ISIN continuity or specific physical-certificate conversion is inferred.
6. **Infosys historical names/security:** SEBI 2025 and NSE 2021 filings support the company name chronology and current listed ISIN INE009A01021. The SEBI ISIN directory separately lists Infosys Technologies Limited FV Rs.10 (INE497001011; Demat ISIN INE009A01013) and FV Rs.5 (INE666001016). No predecessor/current ISIN chain is asserted; NSDL/CDSL lifecycle and face-value corporate-action evidence remain required.
7. **Abhishek Cements → Radico Khaitan:** the issuer-published ROC certificate reproduces the BIFR reverse-merger/name-change record dated 20-Feb-2003. This establishes a corporate-history lead only. It does not establish any particular holder's allotment, certificate validity, folio balance, dividend payment or IEPF transfer.
8. **Historical CSE/DSE issuers:** several rows preserve contradictory listing dates and statuses (for example, CSE profile “Suspended” versus CSE database “De-listed”). Those observations must remain separate until the operative order and security history resolve them.
9. **NSE suspension/delisting timelines:** the SecUR records include separate suspension notices and later delisting-order dates whose chronology is explicitly unresolved. Do not collapse them into one event.

The issuer-verification register includes unresolved, provisional, conflicting and secondary-only assessments. Two security-history records were added for the Suven/Cohance listed share class and IB Infotech; these strengthen specific primary-source links but do not close the remaining nationwide lineage gaps. At least one CIN-prefix conflict is explicitly unresolved; two candidate identities are marked “do not merge.” The 1999 SEBI notice name, a similar modern company name, an exchange code or an active ISIN alone is not enough to prove legal succession or physical-certificate continuity.

**Conclusion:** historical lineage reconciliation is partial, not complete. Unresolved/conflicting links are retained as such; no holder entitlement is inferred.

## 4. Privacy, false-positive and accessibility review

### Automated/internal checks that passed

- Synthetic personal clues were entered into the actual browser form; requests were restricted to GET/HEAD and no request body carried the clue values.
- Test assertions found no personal clue in the page URL, localStorage, sessionStorage or cookies.
- Personal clues are not used by the issuer-name matching function. The company clue alone searches issuer-name/alias fields.
- Private Limited and Limited are kept distinct by the matcher.
- Duplicate display names with distinct issuer identifiers are not silently merged; the UI warns users to verify each identity.
- Unsafe external URLs (including a synthetic javascript: URL) are rejected.
- Partial-source failure and no-result states are distinct; a missing public row is not represented as “no holding.”
- Form controls have associated labels; actions have accessible names; skip link, main landmark, navigation landmark, polite live regions and visible focus indicator are tested.
- Text/button contrast checks in the browser suite passed the configured WCAG AA 4.5:1 threshold.
- Responsive checks passed at the site-wide test widths and Finder tests exercised 360, 390, 768, 1280 and 1366 px.

### Limits and independent review status

These are repository CI/browser tests and an internal source/data audit. They do not constitute an external independent human audit, full WCAG conformance certification, assistive-technology testing across screen readers, or a legal/privacy opinion. No external reviewer has been engaged or supplied. Therefore the user-requested **independent** privacy, false-positive and accessibility review is not certified complete.

## 5. Acceptance matrix

| Requested item | Status |
|---|---|
| Successful exact-main Pages deployment | **Passed** for SHA 0589518f4685e08daa7021934f2deff49482014a |
| Live browser test of published Finder | **Passed** for the same SHA |
| Verify all 39 public registers | **File presence/parse/row-count audit passed**; direct source-link completeness and live source revalidation remain partial |
| Verify row counts | **Passed**; corrected snapshot total is 2,837 |
| Verify freshness and provenance | **Partial**; historic dates and review-date gaps are disclosed; 454 rows in registers with a configured URL field have that field blank; 84 alias-candidate rows have no configured URL field |
| Reconcile historical company/successor-security relationships against primary evidence | **Partial**; supported links are identified, unresolved conflicts and ISIN continuity gaps remain |
| Independent privacy/false-positive/accessibility review | **Not certified**; automated/internal tests passed, external independent review not obtained |
| Publish final acceptance report | **Published by this report** |
| Avoid exhaustive nationwide personal-investor claim | **Passed**; explicit product boundary is retained |

## 6. Final product wording

Approved description:

> VARTA Individual Wealth Finder helps organise private clues locally, search a limited set of public issuer-level evidence registers by company name, explain the source and limitations of issuer matches, and route personal holding checks to official MCA/IEPFA, issuer/RTA and depository services.

Prohibited descriptions:
- “Searches every Indian shareholder.”
- “Finds all forgotten shares nationwide.”
- “No result means no shares.”
- “A company-name match proves ownership.”
- “2,837 verified issuers” or “2,837 investor records.”

## 7. Remaining closure conditions

1. Provenance-status and VARTA review-date fields are now added to the issuer-year, RTA, identity and verification registers; the alias evidence date mapping is corrected. Rows without source URLs remain explicitly unresolved/workqueue/access-blocked rather than being filled with invented links. Retrieve primary source documents to close remaining gaps.
2. Retrieve the original BSE archive notice and certified MCA name-history records for Hi-Tech Winding Systems; resolve the Suven/Cohance CIN discrepancy and ACC former-name discrepancy using certified MCA records; continue the Infosys old/current ISIN and remaining depository crosswalks listed above.
3. Obtain a genuinely independent reviewer for privacy, false-positive and accessibility sign-off, including screen-reader/keyboard review and documented findings.
4. Keep private investor-level searches on official authenticated channels; do not build or imply a public personal-investor database.
5. Re-run exact-main CI/Pages/live acceptance after any changes and update this report with the new SHA.

**Final verdict:** The deployed public-evidence Finder has passed its exact-main technical deployment and browser gate. It is accepted only for the narrow issuer-evidence and official-handoff scope stated above. The broader completion request is **not fully accepted** until the remaining provenance, lineage and independent-review conditions are closed.


## 8. Primary-source lineage corrections added in follow-up audit

- **Indian Beverages / IB Infotech:** the previous row's ISIN mapping was incorrect. SEBI's 2013 detailed public statement confirms CIN L30006MH1987PLC045529 and the name change effective 15-May-2000. The SEBI ISIN directory distinguishes active equity ISIN INE162901016 from Demat ISIN INE678B01013. INE555201016 belongs to IB Industries Ltd. The record now leaves predecessor ISIN blank and records the separate demat identifier.
- **Suven / Cohance:** primary sources establish the merger effective 01-May-2025, listed issuer name change effective 07-May-2025 and exchange trading name/symbol effective 19-May-2025. BSE scrip 543064 and listed equity ISIN INE03QK01018 remain the same. The old and current CIN values differ across the 2022 SEBI offer statement and 2025 annual report; this remains explicitly unresolved until certified MCA history is obtained.
- An independent-review request is open as [VARTA issue #128](https://github.com/ashubagri/Varta/issues/128). It requests synthetic-data-only review and does not claim an independent sign-off.


## 9. ACC and Infosys primary-source corrections

- **ACC:** corrected the prior VARTA CIN from the erroneous `L26940GJ1936PLC149771` to the SEBI-confirmed `L26940MH1936PLC002515`. SEBI 2017 and 2022 records agree on the 01-Sep-2006 effective name change but conflict on whether the predecessor name was The Associated Cement Companies Limited or ACC Cements Limited. Both names remain searchable and explicitly conflicted pending certified ROC history. Current equity ISIN: `INE012A01025`.
- **Infosys:** separate SEBI directory records for FV Rs.10 and FV Rs.5 under Infosys Technologies Limited are recorded separately from current Infosys Limited ISIN `INE009A01021`. No ISIN succession or physical certificate conversion is inferred without depository lifecycle evidence.

## 10. 23-Dec-2026 follow-up — register audit closure and source corrections

**Pre-report-update implementation/data baseline:** `0f0cf5aa7f94546069344b27a9a52fa213510d7a`. This SHA contains the new OGD candidate regression test; its exact-main GitHub workflows were queued at the time of this update. A report-only commit creates a new SHA and requires fresh exact-main checks.

### 10.1 All 39 structural audit entries now have recorded outcomes

The structural ledger contains 39 rows. **Zero rows remain marked “OPEN — structural count only.”** One row is metadata-only; the other 38 have individual audit/data-quality/source-access outcomes. This is a closure of the structural-audit workqueue, **not** a claim that all 39 files are fully primary-source verified or that all records are true/complete. Several audit outcomes explicitly retain source-access errors, missing evidence, identity conflicts or coverage gaps. The denominator includes metadata and workqueue files, not 39 verified issuer registers.

### 10.2 Source and data corrections

- **IEPF public disclosures (23 rows / 23 URLs):** all 23 URL targets attempted; 12 readable and 11 reader-inaccessible/verification challenged. Corrected Cohance VFS-0129 from an unrelated IREDA-hosted PDF to the NSE-hosted Business Standard newspaper PDF containing the 17-Dec-2026 Cohance notice. The 05-Mar-2027 claim deadline and post-19-Mar-2027 prospective transfer remain a pre-transfer notice, not a completed transfer.
- **Issuer dividend disclosures (46 rows / 37 URLs):** all 37 distinct URLs attempted; 18 readable and 19 reader-inaccessible/verification challenged. Corrected DIV-0040 to the same correct NSE-hosted newspaper PDF. Seven transfer_due_date fields remain blank; blank is not zero. Annual-report aggregate balances, future due dates, completed transfers and paid-dividend disclosures remain separate evidence classes.
- **Corporate action history (8 rows / 13 URL targets):** 6 readable and 7 reader-inaccessible. Fixed duplicate action ID: India Glycols proposed split retains CA-0003; Radico Khaitan historical legal-identity event is now CA-0008. Added a regression test requiring unique action IDs. Vesuvius old ISIN, Charms execution/depository evidence, IFSL individual rights allotment, JMA exact dividend payment date and Radico holder-specific certificate mapping remain unresolved.
- **Company identity aliases (84 rows):** 70 distinct VARTA IDs and all 70 canonical issuer labels match the SEBI 14-Sep-1999 notice cohort exactly. Fourteen additional candidate/variant rows remain unverified. VFS-0039 retains two same-name rows because their CSE and SEBI evidence sources differ; they are not exact duplicate full rows.
- **IEPF issuer filing index (164 rows):** 82 VARTA IDs, exactly 82 IEPF-2 and 82 IEPF-4 rows, no invalid pairs or exact duplicate rows. Only 28 rows have issuer-specific aggregate disclosure fields; 136 do not. **Zero original MCA IEPF-2/IEPF-4 filing receipts are verified.** The generic MCA service URL is guidance, not issuer filing proof.
- **Issuer-year coverage (352 rows / 71 VARTA IDs):** six FY labels from FY2020-21 through FY2025-26; 16 direct report URLs, 336 without document_url; 331 annual-report rows remain “Not yet checked”; 336 IEPF-2 and 336 IEPF-4 statuses remain “Not yet checked”; 340 suspense and 340 RTA statuses remain “Not yet checked.” VFS-0021 has six FY rows while VFS-0124 has one, so the matrix is not rectangular. “Not yet checked” and access-restricted are not proof of no filing.
- **CSE 217 / OGD crosswalk:** 217 CSE notice rows reconcile exactly by serial, scrip code, historical company name and notice reference. The candidate file has 228 rows across 217 research IDs because 11 CSE IDs have two different-CIN OGD candidates. Match statuses: 109 no match, 100 alias candidates and 19 exact-name candidates; none is verified legal identity.
- **SEBI 1999 / OGD candidates:** 70 OGD rows map to all 70 SEBI notice VARTA IDs. Statuses: 35 no match, 34 alias candidates and 1 exact-name candidate. ACME VFS-0001 OGD CIN `U01711KA1992PLC013218` conflicts with the `L01711KA1992PLC013218` CIN in an official MCA company-name list cited in the issuer-year research note. This L/U prefix conflict remains unresolved; neither candidate is selected.
- **Hi-Tech Winding / Gujarat Winding:** the issuer FY2024-25 annual report filed with BSE corroborates the current name, former name and CIN `L22122GJ1988PLC010503`, and reports the name-change special resolution dated 26-Dec-2024. The 20-Feb-2025 date remains carried from a BSE notice copy; the ROC fresh certificate and exact legal effective date were not retrieved. No ISIN continuity is inferred.

Dated audit notes for the source-access and candidate datasets are stored under `data/forgotten-shareholders/research/register-audits/`.

### 10.3 Exact-main workflows after the OGD regression test

For pre-report-update SHA `c8cf7912bc824d2cf7677e453e0d21dde98fd3a6`:
- Site checks run [51329508466](https://github.com/ashubagri/Varta/actions/runs/51329508466): **queued**.
- Finder live acceptance run [51329508434](https://github.com/ashubagri/Varta/actions/runs/51329508434): **queued**.
- GitLab mirror run [51329508411](https://github.com/ashubagri/Varta/actions/runs/51329508411): **pending**.

No green result is claimed for this SHA. The test suite includes new assertions for the CSE/OGD crosswalk, all 11 multiple-CIN groups, the SEBI cohort and the ACME CIN conflict. Fresh exact-main site checks, Pages deployment and live browser acceptance must pass on the final report commit before technical acceptance can be updated.

### 10.4 Remaining release blockers

1. Independent human review issue [#128](https://github.com/ashubagri/Varta/issues/128) remains open and unassigned. The project owner must nominate/arrange a reviewer who did not develop the Finder. Automated tests do not substitute for signed independent privacy, false-positive and accessibility findings.
2. Suven/Cohance CIN/ROC transfer history, ACC predecessor-name conflict, ACME CIN-prefix conflict, selected historical ISIN/security continuity and holder-specific physical-certificate conversion remain unresolved pending primary evidence.
3. Eleven IEPF-public-disclosure URLs, nineteen dividend-register URLs and seven corporate-action URL targets were reader-inaccessible in the respective passes. Access errors are not proof of dead links; alternate issuer/exchange retrieval remains needed.
4. The issuer-year workqueue remains largely unreviewed (331 annual-report rows not yet checked); original issuer-specific IEPF-2/IEPF-4 receipts are not verified in the 164-row filing index.
5. No nationwide personal-investor search or exhaustive nationwide issuer coverage is claimed.

**Updated verdict:** the 39-file structural audit workqueue is closed in the sense that every file has a recorded audit outcome and no structural-only OPEN row remains. Source verification, historical lineage and independent human review are still incomplete. The Finder remains limited to public issuer-evidence discovery and official personal-verification guidance. Overall acceptance remains withheld.

## 11. 23-Dec-2026 follow-up — Suven/Cohance CIN transition corroboration

An additional independent LEI record was checked after the register audit. The LEI record for `335800QWT92US4D7HR32` identifies Suven Pharmaceuticals Limited as the previous legal name, gives the current CIN `L24299MH2018PLC422236`, lists the Ministry of Corporate Affairs as registration and validation authority, and marks the record `FULLY_CORROBORATED`. It records a legal-address change effective 10-Feb-2025 18:30 UTC and legal-name change effective 06-May-2025 18:30 UTC. The LEI history records the previous CIN `L24299TG2018PLC128171` changing to the current CIN on 11-Feb-2025. The UTC timestamps correspond to the following calendar day in India, consistent with the issuer's 07-May-2025 name-change disclosure. Sources: [Bloomberg LEI record](https://lei.bloomberg.com/leis/view/335800QWT92US4D7HR32), [India LEI record history](https://indialei.in/detailed-information/361338/335800QWT92US4D7HR32/cohance-lifesciences-limited/), and [Cohance issuer disclosure dated 7-May-2025](https://www.cohance.com/wp-content/uploads/2025/06/SuvenPharma_SE_intimation_name_change.pdf).

This materially corroborates that the former/current CINs and Hyderabad/Maharashtra registered-office records are successive observations of the same LEI entity, rather than evidence of a second unrelated company. It narrows the identity gap but does **not** replace the certified MCA INC-22/registered-office transfer filing or a complete ROC event history. The report and register therefore continue to require the certified MCA document before the primary-document lineage gate is marked closed.


## 12. 23-Dec-2026 follow-up — source triage, public register correction and MCA VPD route

**Implementation/data baseline before this report refresh:** `868b37608e60c6af0f0c3705800ae6c6a8ff930a`. This report and the cross-device handoff are updated together in the same commit. A new exact-main CI, Pages and live-browser run is required for that resulting commit.

### 12.1 Public register count correction

The live `forgotten-shareholders.html` page had stale starter counts. It now reports **8 corporate-action records, 46 issuer-level dividend-disclosure records and 12 company-name/successor event records**, matching the current CSV row counts. The page explicitly states these are record counts, not unique-issuer or investor counts, and no record proves any individual's entitlement.

### 12.2 Primary-source issuer/security batch

A dated source-triage batch covers seven historic issuer leads and 35 issuer-year workqueue rows: VFS-0004, VFS-0006, VFS-0008, VFS-0009, VFS-0010, VFS-0011 and VFS-0023. The detailed note is `data/forgotten-shareholders/research/register-audits/annual-report-and-lineage-source-triage-2026-12-23-batch-01.md`.

- **ALPS MOTOR FINANCE:** NFRA's government-hosted 31-Mar-2021 listed-company reconciliation records the issuer active on BSE with CIN `L65923DL1987PLC027305`; an issuer-originated 2020 BSE filing identifies scrip 538423 and MCS Share Transfer Agent at that date. This does not resolve the existing ISIN conflict or current listing/RTA status.
- **AMIGO EXPORTS:** MCA's 2010 vanishing-companies list records incorporation 17-Nov-1989 and issue size ₹3.30 crore; SEBI's Southern Region list corroborates the historical issuer name. No current CIN/security continuity is inferred.
- **AQUA DEV INDIA:** MCA's 2010 list records incorporation 31-May-1993 and issue size ₹8.30 crore; SEBI's 1999 notice includes the historical name. CIN and security continuity remain open.
- **ARROW SECURITIES:** SEBI's current ISIN directory lists equity ISIN `INE409601015` as ACTIVE for ARROW SECURITIES LIMITED, alongside the 1999 historical notice name. New security-history record SEC-0121 added. This does not establish BSE/NSE admission or current exchange trading.
- **AVR SECURITIES:** MCA's 2010 list records incorporation 14-Nov-1994 and issue size ₹2.47 crore; SEBI's ISIN directory lists `INE430701016` as ACTIVE for A V R SECURITIES LIMITED. New security-history record SEC-0122 added. CIN and exchange admission/trading continuity remain unverified.
- **BHAVNA STEEL CAST:** MCA's 1989 company-registration evidence and Gujarat defaulting-companies list support the historic CIN/company-number lead; SEBI and Lok Sabha sources describe historical regulatory/not-traceable status, not a present liquidation conclusion.
- **GIRISH HOTELS RESORTS AND HEALTH FARM:** MCA's official company-registration list records CIN `L55101GJ1991PLC015136` and registration date 04-Mar-1991. Current status, listing, ISIN and RTA remain unverified.

The 35 issuer-year rows have updated source-triage dates and a link to the audit note. **No annual-report status was upgraded** because the actual FY reports were not retrieved and reviewed. The annual-report workqueue therefore still has 331 rows marked “Not yet checked”; 5 are access restricted and 16 are reviewed. “Last checked” in this batch means identity/security source triage, not annual-report review.

### 12.3 MCA VPD/GCC is now a required IEPF filing retrieval route

MCA's current V3 FAQ states that company/LLP public documents, including company-filed forms from the beginning to date, can be viewed/downloaded through VPD/GCC Public Documents. The VARTA IEPF-2/IEPF-4 index now directs the next audit pass to search by verified CIN, record the exact filing title/date/SRN and distinguish original forms from annual-report disclosures and nodal-officer directory results.

The 164-row IEPF filing index has been updated with this retrieval instruction. **Zero original issuer-specific IEPF-2/IEPF-4 receipts are newly verified.** The live VPD search was not executed in this pass: the connected browser-research wallet was below zero, so the browser run did not start. No login, payment, investor-wise attachment access or bypass was attempted. The new audit note is `data/forgotten-shareholders/research/register-audits/iepf-vpd-retrieval-path-2026-12-23.md`.

Sources: [MCA V3 company-services FAQ](https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/company-services/others.html), [MCA IEPF FAQ](https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html), [MCA IEPF services](https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html), [official IEPF-4 form](https://www.mca.gov.in/bin/ebook/dms/getdocument?actionType=open&doc=MTMzNTI%3D&docCategory=Forms), [IEPF-2 instruction kit](https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-2-20240718.pdf), and [MCA V3 e-filing steps/SRN guidance](https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/e-filing2/steps-for-e-filing.html).

### 12.4 Exact-main technical status at the pre-report baseline

For baseline SHA `868b37608e60c6af0f0c3705800ae6c6a8ff930a`:
- VARTA site checks run [51334944881](https://github.com/ashubagri/Varta/actions/runs/51334944881): **queued**.
- Finder live acceptance run [51334944673](https://github.com/ashubagri/Varta/actions/runs/51334944673): **queued**.
- GitHub Pages deployment run [51334943192](https://github.com/ashubagri/Varta/actions/runs/51334943192): **queued**.
- GitLab mirror run [51334944750](https://github.com/ashubagri/Varta/actions/runs/51334944750): **pending**.

No green result is claimed. The report/handoff commit creates a new main SHA and therefore requires fresh exact-SHA site checks, Pages deployment and live desktop/mobile acceptance.

### 12.5 Independent review deferred by project owner

The project owner explicitly requested that the independent reviewer be left for the time being. The hourly automation was updated not to repeatedly ask for or arrange a reviewer. The independent privacy/false-positive/accessibility gate remains **outstanding**, is not waived or passed, and will remain deferred until the owner reopens it.

**Updated verdict:** additional primary-source triage, issuer-security observations, MCA VPD retrieval instructions and public-page count corrections have been committed. Annual-report review, original IEPF receipts, remaining source retrieval, primary security continuity and latest exact-main technical acceptance remain incomplete. Overall acceptance remains withheld.


## 13. 23-Dec-2026 follow-up — second primary lineage batch

A second source-triage batch covers four additional issuer leads and 20 issuer-year workqueue rows. Detailed evidence and limitations are recorded in `data/forgotten-shareholders/research/register-audits/issuer-lineage-source-triage-2026-12-23-batch-02.md`.

- **Chirau Finance Investment and Leasing / Sadhna Broadcast (VFS-0013):** issuer-published documents identify Sadhna Broadcast Limited as formerly Chirau Broadcast Network Limited and formerly Chirau Finance Investment and Leasing Company Limited, CIN `L92100DL1994PLC059093`. A 2015 EGM notice records a proposal to change the name to Sadhna Broadcast, subject to ROC approval. The exact ROC effective date remains unverified. Added security-history observation SEC-0123 and event NAME-0013.
- **CILSON Finance (VFS-0014):** SEBI's current ISIN directory lists ISIN `INE049101012` as ACTIVE for CILSON FINANCE & INVESTMENT LIMITED. Existing MCA CIN and CSE scrip 13069 evidence remain separate. Added SEC-0124; no current exchange trading or post-delisting continuity is inferred.
- **EFCON Securities (VFS-0019):** MCA's 2013 NBFC register records CIN `L67120GJ1994PLC021494`; SEBI's ISIN directory lists `INE544701019` as ACTIVE; CSE's database displays scrip 015029, listing date 06-Jul-1995 and status “Under Liquidation”. Added SEC-0125 through SEC-0127. The CSE status is not treated as a court/NCLT liquidation order, and ACTIVE ISIN status is not proof of exchange trading.
- **Esskay Telecom / ETL Infrastructure Finance (VFS-0020):** NSDL's May-2020 register lists ESSKAY TELECOM LIMITED, ISIN `INE913C01012`, Listed/Active as at 31-May-2020. RBI's NBFC register as at 31-Dec-2024 records “Esskay Telecom Ltd (Name as per MCA - ETL Infrastructure Finance Limited)” with CIN `U32204WB1993PLC060443`. Added SEC-0128/0129 and event NAME-0014. ROC effective date, CIN-prefix history and post-2020 ISIN continuity remain unresolved; secondary BSE scrip 531478 is not upgraded.

The 20 issuer-year rows have dated source-triage notes, but **no annual reports were reviewed** and no IEPF filing receipt was obtained. The annual-report statuses remain unchanged.

**Updated verdict:** primary lineage evidence has improved, but certified ROC history, operative liquidation/delisting records, current security/RTA continuity, annual-report review, original IEPF receipts, source accessibility and exact-main technical acceptance remain incomplete. The independent reviewer remains deferred by the project owner and outstanding. Overall acceptance remains withheld.


### 13.1 Security-history identifier integrity check

The nine newly appended security observations initially reused identifiers already assigned to earlier issuer records. The duplicate IDs were corrected in the security-history register by assigning the new observations unique IDs SEC-0121 through SEC-0129. The resulting register was re-parsed: **129 rows, 129 unique record IDs, zero duplicate composite keys and zero blank source URLs**. Earlier records (including the JMA, Blue Star and other 2026 issuer observations) retain their original IDs. This correction changes record identifiers only; it does not alter the underlying source conclusions.


## 14. 23-Dec-2026 follow-up — corporate-action alternate-source recovery

A further alternate-source pass has closed two important old/new ISIN gaps and improved the primary evidence for several other corporate actions. Full source and limitation notes are in `data/forgotten-shareholders/research/register-audits/corporate-action-alternate-source-retrieval-2026-12-23-batch-01.md`.

- **Vesuvius India (CA-0001):** confirmed old ISIN `INE386A01015` → new ISIN `INE386A01023`, record/ex-date 10-Jun-2025, 1 ₹10 share to 10 ₹1 shares. BSE/NSE issuer notices, NSE circular, CDSL/NSDL activation letters and the issuer's 12-Jun-2025 depository confirmation support aggregate debit/credit execution on 11-Jun-2025. The security-history register now records the old/new ISINs and CIN separately as SEC-0130 to SEC-0132.
- **India Glycols (CA-0003):** confirmed old ISIN `INE560A01015` → new ISIN `INE560A01023`, member approval 22-Jul-2025, record/ex-date 12-Aug-2025, and 1 ₹10 share to 2 ₹5 shares. NSDL/CDSL confirmations show the aggregate debit/credit execution on 13-Aug-2025. Company share count doubled from 3,09,61,500 to 6,19,23,000 while paid-up capital remained unchanged. Added SEC-0133 to SEC-0135.
- **Interactive Financial Services (CA-0005):** official issuer Letter of Offer and FY2024-25 annual report were opened and checked. The offer was 13:10 at ₹30; the annual report confirms 39,17,030 shares allotted on 10-Feb-2025. Its FY2024-25 IEPF statement says IEPF provisions were not applicable during that year only.
- **Jullundur Motor Agency (CA-0006):** the readable 11-Dec-2026 NSE filing contains a joint company/RTA/secretarial-auditor extinguishment certificate and CDSL confirmation. It verifies 12,57,654 demat and 2,100 physical shares, total 12,59,754. Holder-specific physical certificate fields were deliberately excluded from VARTA.
- **Radico Khaitan (CA-0008):** the issuer MOA/AOA was opened and confirms the BIFR order dated 30-Dec-2002 and ROC certificate dated 20-Feb-2003 for the Abhishek Cements reverse merger/name change.
- **Charms Industries (CAH-0004):** the official scheme page and FY2023-24 annual report provide accessible alternate evidence for the scheme proposal and list the NCLT order/record-date documents. The FY2025-26 annual-report URL and NCLT order PDF were not readable in this pass; the final 2026 chronology remains recorded in the existing row but still needs alternate primary retrieval for independent revalidation.

These are company-level corporate-action and depository records. They do not prove any individual's record-date holding, entitlement, tender allocation or actual credit. Depository record counts are not unique investor counts and must not be added across NSDL and CDSL.

**Updated verdict:** two corporate-action ISIN transitions are now reconciled with primary depository evidence; the Vesuvius and India Glycols old/current security gaps are closed at issuer/security level. Charms' final NCLT documents and other source-access gaps remain open. Finder acceptance is still withheld.


## 15. 23-Dec-2026 follow-up — Charms capital-reduction status independently corroborated

A regulator-filed SEBI Draft Letter of Offer (Nov-2026) now provides a readable primary-source route for the Charms Industries capital reduction, even though the original NCLT order PDF remains unreadable in this pass.

- SEBI's DLoF §8.3 (pp.29-30) states that the NCLT Ahmedabad order dated 26-Mar-2026 in CP 4 of 2025 sanctioned reduction from 41,06,100 shares of ₹10 to the same number of ₹1 shares; the ROC registered the order on 21-Apr-2026; the record date was 20-May-2026; and BSE granted listing approval on 14-Aug-2026.
- The same SEBI filing states that old ISIN `INE442C01012` was suspended, new ₹1 ISIN `INE442C01020` was allotted, and temporary ISIN `IN8442C01029` was disclosed.
- Critically, as of the Nov-2026 DLoF, the corporate action to credit the new ₹1 shares to demat accounts and BSE trading approval were still pending. Shares remained suspended from trading. Only shares actually credited under the new ISIN could be tendered in the open offer.
- Added SEC-0136 to SEC-0139 for old/new/temporary ISINs and CIN. Updated CAH-0004 to distinguish legal effectiveness from pending depository credit and trading approval.

Source: [SEBI Draft Letter of Offer, Charms Industries Limited](https://www.sebi.gov.in/sebi_data/commondocs/nov-2026/Charms%20Industries%20Limited_DLO_p.pdf#page=29).

This closes the earlier gap in regulator-level evidence for the NCLT/ROC/record-date chronology, but it does **not** prove any holder's new-ISIN credit. Current post-Nov-2026 depository and BSE status must still be rechecked. The original NCLT order PDF remains a separate source-access item.


## 16. 23-Dec-2026 follow-up — SEBI physical-security special-window checklist

The latest main change in `individual-wealth-finder.html` expands the special-window document checklist. I rechecked the underlying SEBI circular dated 30-Jan-2026 (Circular No. HO/38/13/11(2)2026-MIRSD-POD/I/3750/2026) against the official SEBI circular landing page and the circular text.

- The window runs **05-Feb-2026 through 04-Feb-2027** and covers qualifying physical securities sold/purchased before 01-Apr-2019, including qualifying earlier requests that were rejected, returned or not attended to.
- The circular requires the original security certificate, transfer deed executed before 01-Apr-2019, available purchase proof, prescribed KYC, a DP-attested Client Master List not older than two months, and the prescribed undertaking-cum-indemnity. The original certificate and qualifying transfer deed are material eligibility conditions; the page should not imply that every old physical certificate qualifies.
- Securities transferred through the window are credited only in demat form and remain locked in for one year from registration of transfer. IEPF-transferred securities and transferor/transferee disputes are excluded. Listed companies/RTAs are directed to process complete requests within **70 days**.
- This is a procedural route, not a guarantee of transfer, title or entitlement. It does not replace issuer/RTA verification or the separate IEPF/legal-heir process.

Primary source: [SEBI circular, 30-Jan-2026](https://www.sebi.gov.in/legal/circulars/jan-2026/ease-of-doing-investment-special-window-for-transfer-and-dematerialisation-of-physical-securities_99411.html). The current page wording is consistent with the circular's scope, document list, exclusion, lock-in and 70-day processing direction.

**Acceptance impact:** this is a verified guidance improvement only. It does not close any of the 39-register audit, issuer-lineage, 14-scenario actual-UI, independent-review, or exact-SHA deployment gates. Overall acceptance remains withheld.
