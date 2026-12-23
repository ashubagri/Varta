# Individual Wealth Finder — 11:45 IST alias evidence audit

Repository: https://github.com/ashubagri/Varta  
Main SHA before handoff: `48dfa146fea3daba7236241472668595ebc45e48`

## Work completed

- Individually assessed all 14 rows in `issuer-alias-evidence-register.csv` across 6 VFS identifiers. These are 14 relationship records, not 14 issuers.
- Updated ALIAS-0006 to distinguish the surviving listed Suven Pharmaceuticals Limited (renamed Cohance Lifesciences Limited) from the unlisted Cohance Lifesciences Limited transferor that merged into it.
- Primary documents support the surviving listed issuer's name change effective 2025-05-07, the exchange name/symbol change effective 2025-05-19, and retention of listed equity ISIN `INE03QK01018`.
- The 2023 SEBI offer document records pre-change Suven CIN `L24299TG2018PLC128171`; the 2025 MCA name-change certificate and FY2025-26 issuer annual report record post-change CIN `L24299MH2018PLC422236`. The certified MCA registered-office/ROC jurisdiction transfer history has not been obtained. Do not assert CIN continuity.
- The unlisted transferor's shares and the 2025 merger allotment remain separate from the listed Suven share class; no holder-level allotment or physical-certificate continuity is inferred.
- ACC predecessor-name conflict is narrowed but not closed. The BSE-hosted ACC Annual Report 2006 records the 01-Sep-2006 change from The Associated Cement Companies Limited; the issuer's 2016 sustainability report also says the company was incorporated in 1936 under that name. The 2022 SEBI Letter of Offer instead says ACC Cements Limited was the original name. The alias, identity and security-history rows now record this contemporaneous-primary evidence and retain the contradictory later SEBI statement; certified ROC history is still required.
- Infosys Form 20-F 2022 was directly checked and confirms the chronology from Infosys Consultants Private Limited (incorporated 1981-07-02) to Infosys Technologies Private Limited (April 1992), Infosys Technologies Limited (June 1992), and Infosys Limited (June 2011).
- Birla Corporation issuer/ROC chronology and the Radico issuer-published ROC certificate were checked. The SEBI 1999 notice was directly opened; it is a historical notice/lead, not a legal name-change certificate.
- Secondary/mirrored sources for Hi-Tech Winding/Gujarat Winding, Interactive Financial Services/Ideaum, and the Acme U-prefix CIN remain provisional. The MCA-hosted historical-list URL returned an access error in this web-reader check and is not represented as freshly revalidated.
- Corrected the provenance ledger's duplicate `issuer-rta-contact-directory.csv` entry: retained the newer 2026-12-23 audit and removed the older 2026-12-22 structural-only duplicate.
- Added the 19th unique provenance entry for `issuer-alias-evidence-register.csv`; updated its structural audit outcome. The 39 structural rows now reconcile to 24 unique provenance entries and 18 configured files without an individual provenance entry. The 39-file denominator includes metadata/queue files and must not be described as 39 fully verified public issuer registers.

## Source references checked

- SEBI 1999 vanishing-companies notice: https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
- Infosys Form 20-F 2022, history section: https://www.infosys.com/investors/reports-filings/annual-report/form20f/documents/form20f-2022.pdf#page=37
- Birla Corporation issuer history: https://birlacorporation.com/investors/talavadi-amalgamation/court-convened-meeting.pdf#page=7
- Radico Khaitan issuer-published ROC certificate: https://www.radicokhaitan.com/wp-content/uploads/2025/01/Memorandum-Articles-of-Association.pdf#page=4
- Cohance issuer name-change disclosure and attached MCA certificate: https://www.cohance.com/wp-content/uploads/2025/06/SuvenPharma_SE_intimation_name_change.pdf
- Cohance/NSE FY2025-26 annual report: https://nsearchives.nseindia.com/annual_reports/AR_30685_COHANCE_2025_2026_A_19070825_26082026195427.pdf
- ACC 2022 SEBI Letter of Offer: https://www.sebi.gov.in/sebi_data/commondocs/aug-2022/ACC%20Limited_Letter%20of%20Offer_p.pdf#page=27

## Files changed

1. `data/forgotten-shareholders/issuer-alias-evidence-register.csv` — refined ALIAS-0006 to separate the surviving listed issuer, transferor, listed ISIN continuity and unresolved CIN transition.
2. `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv` — removed one duplicate older RTA-directory entry; added individual audit for the 14-row alias evidence register.
3. `data/forgotten-shareholders/individual-wealth-finder-register-structural-audit-2026-12-22.csv` — marked the alias evidence register individually audited with source limitations.
4. This handoff.

## Tests and deployment

- No application code or guided-UI test code changed in this batch.
- This handoff commit will trigger exact-SHA site checks and Finder live acceptance. Results must be checked against the resulting handoff SHA; no parent result is inherited.
- Full 14-scenario guided-UI verification and privacy/accessibility review are not claimed complete by this source-audit batch.

## Remaining release blockers

- 18 configured files still have no individual provenance entry; some are research queues or metadata, not public issuer registers. Continue one file at a time and preserve access/source limitations.
- ACC certified ROC history and old security/depository lineage remain unresolved.
- Suven/Cohance certified MCA registered-office/ROC transfer history and transferor security treatment remain unresolved; listed equity ISIN continuity is supported, not a blanket physical-certificate or holder-continuity conclusion.
- Independent reviewer issue #128 remains a hard gate. No independent reviewer report or signed findings have been received. The project author must not fill in reviewer identity or sign-off.
- Full synthetic guided-UI matrix, privacy, accessibility, security and exact final-SHA desktop/mobile live acceptance remain open.
- Product boundary remains public issuer-evidence discovery plus official personal-verification guidance. Private clues stay local; company matches are leads, not proof of ownership or entitlement.

## Next action

Continue the remaining 20 individual provenance audits, prioritising identity/security history and delisting evidence that can be verified from primary issuer/exchange/regulator sources. Do not declare acceptance or claim nationwide personal-investor discovery.


## Post-handoff integrity correction

After the first handoff commit, a CSV quoting issue in the structural-audit row was detected during the 39-file reconciliation. The structural ledger was restored from the pre-edit main snapshot and the alias audit row was re-applied with valid CSV quoting. The repaired file parses as 39 data rows with 9 columns. The provenance ledger parses as 19 unique entries with no duplicate register names; exactly 20 structural files remain without an individual provenance entry. The correction is committed at `5f139737a9f392456b4363aa2f123adb231437e8`. This is a data-ledger integrity correction only; no application or test code changed.


ACC primary-source additions checked in this batch: BSE-hosted 2006 annual report (name change and former name) https://www.bseindia.com/HIS_ANN_RPT/HISTANNR/2006/ACC_LTD-500410-DECEMBER-2006.PDF#page=67 and #page=126; ACC issuer history https://www.acclimited.com/-/media/Project/ACC-Limited/sustanability-report/Reports/ACC-SD-Report_02_240816.ashx#page=12. The 2022 SEBI Letter of Offer continues to conflict at https://www.sebi.gov.in/sebi_data/commondocs/aug-2022/ACC%20Limited_Letter%20of%20Offer_p.pdf#page=27. The three repository evidence rows were updated; no conclusion was promoted to fully resolved legal history.


## Additional company-history-events audit (12:00 IST)

- Individually assessed all 33 rows in `company-history-events.csv`: 27 VFS identifiers, 29 distinct historical/current name labels, 21 distinct source URL targets and 0 exact duplicate full rows. The rows are events, not 33 unique issuers.
- Repaired a duplicate event identifier: the Radico reverse-merger record is now `EVT-0033`; all 33 event IDs are unique.
- Corrected the evidence/status/review-note field alignment for Ganesh Foundry events `EVT-0030` and `EVT-0031`. The 1997 BSE suspension remains an issuer-report statement; the 2022 delisting date remains a secondary lead pending original BSE order.
- 16 records are parliamentary historical findings/name occurrences. They do not prove current legal status or security continuity. Secondary/mirrored records and access errors remain explicitly labelled.
- Direct checks included IFIN issuer Information Memorandum and 2025 BSE filing, CSE company database and 217-company notice, Lok Sabha Q533, NSDL June-2003 bulletin, JMA NSE-hosted post-buyback announcement and Radico issuer-published ROC documents. Several MCA/Lok Sabha/BSE/Ganesh PDFs were not readable through the web reader; an access error is not treated as proof of invalidity.
- Added the 20th unique provenance entry and marked the matching structural row individually audited. The repaired ledgers parse as 39 structural rows and 20 unique provenance rows, leaving 19 configured files without individual provenance entries.
- Files additionally changed: `company-history-events.csv`, the provenance audit CSV and the structural audit CSV.


## CI feedback and schema repair

- The exact-SHA site-check run for `7cca50821bd473ead6eab668ef442e1af49b1bc0` failed in the Python maintenance-test compilation stage (169 tests ran; 4 evidence assertions failed). The failures were caused by this batch's ACC evidence wording/schema edits and the Suven limitation text: the ACC alias evidence status no longer began with the repository's required `Supported —` prefix, the SEC-0112 source URL had been placed in the wrong CSV column, and ALIAS-0006 no longer contained the explicit old-ISIN-continuity limitation expected by the test.
- Repaired ALIAS-0007's required evidence-status prefix and explicit ISIN limitation; restored SEC-0112's 14-column schema with the source URL in `source_url`; restored the explicit `old ISIN continuity` limitation for ALIAS-0006. These repairs are committed at `534f56387df2e42f20256d763c53b66f11d72eb0` and `8e73384a9b928e194640013f63c41411cec2c627`.
- The failure is not being hidden or treated as passed. The new exact-main site-check and live-acceptance runs must pass before any release claim; they were queued at the time of this handoff update.


## Additional national source coverage audit (12:10 IST)

- Individually assessed all 12 rows in `national-source-coverage-register.csv`: 12 distinct official URLs across BSE, NSE, SEBI and MCA; this is a metadata-only source inventory, not an issuer register.
- Direct page checks succeeded for NSE delisting-order index, compulsory-delisting notice route, corporate-action page and scheme-document page. The NSE pages expose the official route but their dynamic issuer/order datasets were not surfaced by the reader; do not treat route availability as full ingestion.
- SEBI January-2026 RTA FAQ is readable and confirms the Q105 routes: BSE/NSE for dividend, annual report and company/RTA information; MCA Master Data for company details. BSE archive, SEBI ISIN directory and MCA IEPF/MCA V3 URLs returned reader access errors. MCA CAPTCHA restrictions remain respected; no bypass attempted.
- The source inventory still records BSE notice annexures as unparsed, NSE 131 delisting-order entries and 20 scheme leads as requiring document-level verification, corporate-action bulk history as pending, SEBI ISIN crosswalk as partial, and nationwide MCA master-data extraction as not started.
- Added the 21st unique provenance entry and marked the structural row individually audited. The 39 structural files now reconcile to 24 unique provenance entries and 18 files without individual provenance entries. This 39-file count includes metadata and queues, not 39 public issuer registers.
- Files additionally changed: `national-source-coverage-register.csv`, provenance audit CSV and structural audit CSV.


## Additional issuer/RTA evidence audit (12:20 IST)

- Individually assessed all 6 rows in `issuer-rta-evidence.csv`: 6 report/website observations across 4 VFS identifiers; 0 exact duplicate full rows. These are report-period observations, not six current RTA mandates or a national RTA directory.
- Charms issuer website currently identifies Bigshare Services Private Limited. Frontline FY2023-24 report names Link in Time; FY2024-25 report names MUFG Intime (formerly Link in Time). This resolves the apparent RTA-name discrepancy as a name transition, not two different RTAs; exact appointment effective date/current mandate remains unverified. The FY2022-23 report URL was not readable in the latest reader check.
- Gujarat Winding Systems FY2024-25 issuer report filed with BSE identifies Skyline Financial Services and states the company was formerly Hi-Tech Winding Systems. JMA FY2025-26 annual report filed with NSE identifies MAS Services Limited.
- Important distinction: the separate Frontline issuer-contact mapping still has a security-code conflict (issuer pages show 531682 versus the other issuer/security record 531685). The RTA name transition is explained; the CIN/security-code mapping is not cleared and contact remains not dispatch-ready.
- Added the 22nd unique provenance entry and marked the structural row individually audited. The 39 structural files now reconcile to 24 unique provenance entries and 17 files without individual provenance entries.
- Files additionally changed: `issuer-rta-evidence.csv`, provenance audit CSV and structural audit CSV.


## Additional regional exchange history audit (12:30 IST)

- Individually reviewed all 24 rows in `regional-exchange-register.csv`: 24 unique exchange IDs/names across 19 regional, 2 national, 1 other nationwide, 1 inter-connected and 1 other exchange categories; 9 distinct source URLs. This is exchange-history metadata, not an issuer register.
- The SEBI stock-exchange directory was directly checked and its own page says it was last updated 17-Jan-2020; do not use it as a current recognition-status source.
- SEBI's 29-Apr-1998 circular was opened and confirms the regional-area assignment of Magadh to Bihar and the historic regional-area table. The 2018 Ahmedabad exit order and 2015 Jaipur exit press release were checked.
- CSE's 30-Jul-2025 notice and SEBI FY2025-26 annual-report extract state CSE's exit proposal remained under process as at 31-Mar-2026; no completed CSE exit order is evidenced. MSEI's SEBI renewal order dated 09-Sep-2025 ran through 15-Sep-2026; later MSEI circulars show activity in October 2026, but no post-expiry SEBI renewal order was located in this check.
- The index omits MSEI and several other current recognised/IFSC exchanges and remains a historical exchange list, not a complete current-recognition register. Most other regional-exchange exit dates are still based on the stale SEBI directory; individual exit orders remain to be retrieved.
- Added the 23rd unique provenance entry and marked the structural row individually audited. The 39 structural files now reconcile to 24 unique provenance entries and 16 files without individual provenance entries.
- Files additionally changed: `regional-exchange-register.csv`, provenance audit CSV and structural audit CSV.


## Additional BSE delisting status-corrections audit (12:40 IST)

- Individually reviewed all 8 rows in `bse-delisting-status-corrections.csv`: 8 unique event IDs, scrip codes and company-name labels; 3 distinct official BSE notice references (2018 rescission/status correction, 2023 compulsory delisting, 2026 compulsory delisting); 0 exact duplicate full rows.
- Direct web-reader attempts for all 3 BSE notice URLs returned access errors. The repository links remain primary BSE source references, but this batch does not claim to have freshly reopened the notices. The source limitations are recorded explicitly in the provenance ledger.
- The 2023 Naisargik ISIN conflict remains unresolved. The 2018 notice is a historical rescission-to-suspension correction and needs later status refresh. The 2026 notice-level delisting records do not establish exit-offer completion or holder payment.
- Added the 24th unique provenance entry and marked the structural row individually audited. The 39 structural files now reconcile to 24 unique provenance entries and 15 files without individual provenance entries.
- Files additionally changed: `bse-delisting-status-corrections.csv` was not altered; only its provenance and structural audit rows were added.


## Identity-ID collision correction — VFS-0096 / VFS-0137 (23-Dec-2026)

- A cross-file consistency audit found that internal ID `VFS-0096` had been assigned to two distinct CSE issuers: **Bhuvan Tripura Industries Ltd** (CSE scrip 12053; 2023 notice serial 25) and **Blue Diamond Securities and Finance Ltd** (CSE scrip 12083; 2023 notice serial 26). This was a material false-positive/identity-collision risk, not a spelling variant.
- Preserved `VFS-0096` for Bhuvan Tripura Industries Ltd and created `VFS-0137` for Blue Diamond Securities and Finance Ltd. The split is based on the separate exact issuer names, CSE scrips and adjacent but distinct serial entries in the CSE notice.
- Reassigned Blue Diamond identity observations, security records `SEC-0048` and `SEC-0049`, and historical-listing record `HLE-0034` to `VFS-0137`. Split the issuer-verification row into separate Bhuvan and Blue Diamond rows; corrected the Blue Diamond row's VFS ID, notice name, candidate entity name and exchange/ISIN identifiers.
- Bhuvan's candidate CIN `L91110GJ1993PLC020268` remains secondary-only and is explicitly not represented as MCA-certified. SEBI's settlement table has a blank ISIN; no ISIN or physical-certificate bridge is inferred.
- Blue Diamond retains candidate CIN `U67120WB1994PLC063672`, CSE scrip 12083 and SEBI ISIN `INE454C01017` as issuer-level evidence observations. CSE scrip-to-ISIN/physical-certificate continuity, current legal status and investor-service route remain unverified. RBI NBFC CoR cancellation is not treated as company dissolution or share extinguishment.
- Updated structural counts: identity evidence remains 115 rows but now maps to 93 internal VFS IDs; security history remains 120 rows; issuer-verification register increases from 136 to 137 rows. Added individual data-quality/provenance ledger entries for identity evidence and security history. These are integrity audits, not claims that every source URL or legal identity has been freshly revalidated.
- Remaining identity exceptions include ten exact-name unresolved rows with no direct source URL, thirteen blank candidate names, and the VFS-0120 L/U CIN prefix conflict. All remain explicitly unresolved.

- Added regression coverage: the local acceptance test now asserts the VFS-0096/VFS-0137 split across identity, security, listing and verification registers and updates the audited total to 2,841 rows. The post-deployment live browser test now searches each public CSE issuer name and asserts the other issuer's evidence does not leak into its results; it also checks the separate scrip codes and the Blue Diamond ISIN. These tests are awaiting the exact-main workflow run.

## SEBI notice-only provenance completion — 23-Dec-2026

- Cross-checked the 10 previously source-less rows in `issuer-identity-evidence.csv` and the 32 previously source-less rows in `issuer-verification-register.csv` against `sebi-vanishing-notice-1999.csv`. All VFS IDs and historical notice-name strings matched exactly.
- Added the official SEBI 14-Sep-1999 public notice URL to those rows. The records remain unresolved at legal-entity level; the source proves only that the historical name appears in the notice, not CIN, exchange listing, ISIN, current status, ownership or entitlement. VFS-0030's “SPECURITIES” vs “Securities” spelling conflict is explicitly preserved.
- Identity evidence remains 115 rows / 93 internal VFS IDs; all rows now have a source URL, but 13 candidate entity names remain blank and VFS-0120's L/U CIN conflict remains unresolved.
- Issuer verification remains 137 rows / 137 unique VFS IDs / 0 duplicate rows or cross-name ID collisions. All rows now have at least one source URL; 32 are explicitly SEBI notice-name-only links. Seventy rows lack CIN, 69 lack exchange code, four candidate entity names are blank and one claim-tool linkage is blank.
- Added a provenance ledger entry for the 137-row issuer-verification register and updated structural outcomes. The audit distinguishes source traceability from legal-identity verification.
- Added a regression test ensuring notice-only URLs match the exact VFS ID/name in the SEBI cohort and do not upgrade unresolved identities.

## CILSON issuer-ID consolidation and listing-evidence ID repair — 23-Dec-2026

- Historical listing audit found CSE scrip 13069 split across VFS-0014 and VFS-0105, with name forms “CILSON FINANCE & INVESTMENT LTD” / “CILSON FINANCE AND INVESTMENTS LIMITED”. MCA historical NBFC register row 5429 confirms CIN L65921DL1994PLC056823, incorporation 10-Jan-1994 and E-2/3 Malviya Nagar, New Delhi; the CSE profile shows the same registered-office address, scrip 13069 and the singular issuer name. The CSE 2023 notice also lists the same scrip/name. These shared CIN/address/scrip facts support one issuer record; certified MCA name-history remains required to resolve the plural/singular legal-name form.
- Consolidated the CSE cohort identity under VFS-0014 (the original 1999 SEBI cohort ID). Reassigned the VFS-0105 identity observation, SEC-0058 and HLE-0043 to VFS-0014. Merged the VFS-0105 issuer-verification row into VFS-0014; the verification register returns to 136 rows / 136 unique VFS IDs.
- Preserved HLE-0004 and HLE-0043 as separate source observations for CSE scrip 13069, with conflicting listing dates 1995-08-05 and 1995-08-03 and differing status snapshots. Do not choose one date or infer an operative delisting date.
- Historical-listing audit found duplicate evidence ID HLE-0003 assigned to both MAA LEAFIN & CAPITAL LTD (VFS-0039) and ANKUSH FINSTOCK LIMITED (VFS-0007). Renumbered the Ankush observation to HLE-0064; no evidence row was deleted. Register remains 63 rows, now 63 unique evidence IDs.
- Added HLE provenance/structural audit: 0 blank source URLs, 12 missing listing dates, 50 missing CIN-at-time, 54 missing later ISIN, 57 distinct VFS IDs after CILSON consolidation. Updated identity/security/verification audits and added a regression test for the CILSON consolidation and HLE evidence-ID uniqueness.
- Primary MCA source: historical NBFC register row 5429, PDF page 150 (printed row number 5429), CIN and registered office. Primary CSE profile confirms scrip 13069, historical name, listing date 05-Aug-1995 and SUSPENDED status. The separate CSE database observation and SEBI order remain source-linked; the SEBI PDF was not independently reopened in this review.

- Post-commit integrity check confirmed the CILSON merge removed only the VFS-0105 duplicate row and retained the separate VFS-0106 issuer row. The exact VFS-0106 record was restored from the pre-merge main snapshot; final verification register is 136 rows / 136 unique VFS IDs with VFS-0105 absent and VFS-0106 present.

## Delisting-event evidence register audit — 23-Dec-2026

- Audited `delisting-evidence-register.csv`: 155 rows, 155 unique event IDs, zero exact duplicate rows, zero blank source URLs, issuer names, event types, known-fact fields or limitation fields.
- 144 rows are not linked to a VFS issuer ID; only 11 rows link to 9 distinct VFS IDs. This is recorded as an identity-crosswalk gap, not silently filled by name matching. There are 151 distinct issuer-name labels, which is not a verified unique legal-entity count.
- Three event rows explicitly carry unknown effective dates. Batch-level events for multiple issuers share event type/date/exchange keys by design; they are not duplicate event rows. Secondary-source leads remain provisional.
- Added the 155-row source-lineage entry, structural audit result and regression test for unique event IDs, source URLs, row completeness and explicit limitations.

## Issuer-level IEPF evidence register audit — 23-Dec-2026

- Audited `issuer-iepfevidence-register.csv`: 18 rows, 18 unique record IDs, 13 issuer-name labels, no exact duplicate rows, no blank required fields and 18 HTTPS source URLs.
- Privacy check found no holder-level names, folios, PAN/Aadhaar, certificate/distinctive numbers, demat identifiers, contact details or other investor data copied into the register.
- The register deliberately mixes annual-report transfer disclosures, pre-transfer notices, due-date schedules, IEPF-not-applicable statements, an issuer website file index, a historical IEPF nodal-officer entry and NSE delisting indexes. These are not interchangeable: pre-transfer notices are not completed transfers, aggregate figures are not holder records, and delisting indexes are adjacent context rather than proof of IEPF transfer.
- Added provenance/structural audit entries and regression tests for record IDs, source URLs, required evidence/limitations fields and personal-data exclusion.

## NSE delisting index and 1999 cohort crosscheck audit — 23-Dec-2026

- `nse-70-cohort-index-crosscheck-2026-12-11.csv`: 70 rows, 70 unique VFS IDs/names, all 70 exact-name checks returned “No exact name match” against 30 distinct issuer/order entries on the NSE official index. This is an exact-name-only negative result; aliases, prior names and individual order PDFs were not reviewed, so it does not prove no NSE listing/order.
- `nse-delisting-committee-order-index.csv`: found two repeated issuer/order-date pairs (SecUR Credentials and Suumaya Industries). Retained the more detailed index note for each and reduced 32 rows to 30 unique issuer/order-date entries.
- `nse-delisting-committee-orders-2016-2018.csv`: 74 unique issuer-name index observations; individual order PDFs not extracted in this pass.
- `nse-delisting-committee-orders-2020.csv`: 27 unique issuer-name index observations; individual order PDFs not extracted in this pass.
- All four files have populated HTTPS source URLs, evidence statuses and review/scope notes. Added provenance and structural audit entries and regression tests. Index inclusion is not represented as final delisting without the underlying order/circular and appeal/stay checks.

## NSE scheme, SEBI Annexure B and Lok Sabha crosswalk audit — 23-Dec-2026

- `nse-scheme-document-index-sample.csv`: 20 unique issuer entries, no blank fields or duplicates. Every row is explicitly an index entry, not a confirmed effective merger; NCLT orders, effective dates, allotment ratios, record dates and successor ISINs remain unreviewed.
- `sebi-capital-market-debarment-1999.csv` and `sebi-debarred-companies-1999.csv`: 49 unique rows each; normalized Annexure B company names reconcile across both files. The official SEBI PR 291/99 states that orders were passed against 49 companies for five years. One row, CALDYN AIRCON LTD., intentionally has no VFS candidate and is explicitly not merged with CALDYN A LTD.
- `lok-sabha-2000-142-company-status-crosswalk.csv`: 49 unique VFS IDs, all exact notice-name matches to the 1999 SEBI cohort; the answer is historical ROC status as reported on 28-Feb-2000 only.
- `lok-sabha-2000-not-traceable-24-crosswalk.csv`: 13 unique VFS IDs mapped into the 24-company government group; 9 exact names, 2 spelling variants not merged, 1 name variant not merged and 1 explicit former-name relationship. The file is not the complete 24-company list.
- Added provenance and structural audit entries and tests. Parliamentary PDFs could not be parsed by the web reader in this review; their official source URLs and page references remain recorded, and no current legal status or security continuity is inferred.
