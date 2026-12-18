## 18 December 2026 — live coverage recount and MCA dataset access clarification

### Recounted source registers on main
- Annual-report queue: **351 issuer-year rows across 71 issuers** (not 350); 15 reviewed, 5 restricted/inaccessible, 331 not yet checked. The extra 71st issuer is only represented for FY2025-26, so the queue is not a complete 71×5 grid.
- IEPF issuer/form queue: 140 rows, exactly 70 IEPF-2 and 70 IEPF-4; all 140 remain `Not verified; no issuer-specific original filing captured`.
- Public issuer-level disclosure register: 8 records. These are annual-report/issuer disclosures, not original MCA filing-history confirmations.
- Company-history events: 31 rows. These are not a complete corporate-action chain.

### New official access-classification finding
- MCA's 20-Nov-2026 Data Framework classifies Company Master Dataset (row 18) as **Open Access (CAT-1)** and gives a framework catalogue volume of 5,825,126. This is not a downloaded-row count.
- The live MCA CDM Company Master page shows CAPTCHA and an Export Data control. Do not bypass CAPTCHA. The correct status is CAT-1 open-access dataset with CAPTCHA-protected export workflow; the full file remains not retrieved.
- The OGD API is not wholly unreachable: authenticated preflight passed in run 50233692202 and the bounded name-query importer queried one issuer in run 50084914535. Full national pagination has not been tested. The OGD RoC-wise resource is a separate stale snapshot whose underlying data cutoff is 03-Nov-2023; the API metadata timestamp 13-Oct-2026 is not its data vintage.
- MCA framework classifies IEPF-2 Corporate Entity and Compliance Master and investor-wise IEPF-4 as CAT-3 Restricted Access. The public MCA nodal-officer search interface is a separate issuer-by-issuer route; no bulk or investor-level extraction is authorised.

### Official source links
- MCA CDM Company Master export interface (CAPTCHA visible): https://mcacdm.nic.in/company-master-details
- MCA CDM Data Framework (20-Nov-2026): https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf
- MCA IEPF FAQ (IEPF-2/IEPF-4 form purposes): https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
- OGD RoC-wise resource (data through 03-Nov-2023): https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data

## 18 December 2026 — cross-device handoff after validation

### Validated main snapshot
- Main SHA before this handoff note: `cdb60fc96e073e33fa366f3ad488d36dbd111e13`.
- Code/data batch commit: `cdb60fc96e073e33fa366f3ad488d36dbd111e13`.
- Files in the final code batch: `tools/test_research_cse_ogd_candidates.py` plus this progress log; earlier related batch files are listed in the preceding sections.
- Site-check run: [50234106000](https://github.com/ashubagri/Varta/actions/runs/50234106000) — **success**. Python compilation and **95 unit tests passed**; HTML/local-link checks and XML sitemap validation passed; **87 responsive page/viewport checks across 29 pages and 3 widths** passed; nine recovery-journey smoke checks passed.
- GitHub Pages deployment: [50234104861](https://github.com/ashubagri/Varta/actions/runs/50234104861) — **success**.
- GitLab mirror for the validated snapshot: [50234105937](https://github.com/ashubagri/Varta/actions/runs/50234105937) — **success**.
- Live public status JSON and 70-row candidate CSV fetched successfully after deployment. Live status JSON ETag: `W/"6b24c7c2-61a"`; last modified 18-Dec-2026 05:42:26 UTC. Candidate CSV Git blob SHA at validated snapshot: `88c5bfa7413e49fc5a2ebc451f62ec23c0b472d1`.

### Latest importer state
- 70 SEBI starter-cohort rows; 1 exact-name candidate, 34 alias-variant candidates, 35 no-match rows, 0 API-error rows. These are discovery classifications only, not legal identity confirmations.
- Last actual issuer-query success: run `50084914535`, one issuer queried; the following scheduled runs processed zero rows because all 70 were already checkpointed. Current run status correctly says `success_noop_all_issuers_checkpointed` and does not advance the successful-refresh timestamp.
- API `updated_date` is metadata (`2026-10-13T09:47:32Z`); the resource page states underlying company data only through `2023-11-03`. Both values are now separately represented in candidate rows and status JSON.
- CSE 217 resolver code and workflow summaries use the same explicit source metadata fields. Its migrated code passed the 95-test suite, but a fresh 217-name resolver execution has not yet been observed after this migration; the scheduled workflow remains the next execution path.

### Remaining blockers and next batch
- National universe: no complete current machine-readable national export has yet been obtained. MCA CDM Company Master export controls are CAPTCHA-protected; do not bypass them. OGD company-master rows are stale to 03-Nov-2023 and the current importer is only the 70-name starter cohort.
- IEPF-2 corporate entity master and investor-wise IEPF-4 are restricted in the MCA framework; do not bulk-ingest restricted or investor-personal data.
- 350 annual-report issuer-year checks, 140 IEPF checks, historic exchange lifecycle, corporate-action wealth chain and successor-security evidence remain incomplete.
- Next batch: run the CSE 217-name resolver at its next scheduled window; then expand issuer-year annual-report reviews using actual BSE/NSE/issuer-hosted documents, keeping each batch in disjoint evidence files and marking partial/unresolved where primary evidence is absent.

### Ownership and synchronization
- GitHub `main` is the only authoritative shared handoff. No device-local draft is authoritative until committed and pushed.
- In-flight files/owners: no uncommitted or device-local work is designated as authoritative. Next execution should re-fetch `main` and reconcile any new mobile/desktop commits before touching a file.

## 18 December 2026 — CSE metadata test fixture correction

The CSE resolver test compares its mapped API update timestamp with the shared OGD metadata value. The importer tests run in the same Python process, so a hard-coded blank expectation was incorrect. This is a regression-test fixture correction only; no source rows or candidate classifications changed.

## 18 December 2026 — CSE regression-test formatting correction

CI isolated the remaining CSE syntax failure to the newly added metadata assertions in `tools/test_research_cse_ogd_candidates.py`; the resolver source itself now has only the intentional escaped newline in its GitHub output writer. The test assertions are separated onto real Python lines. No CSE issuer candidate rows were created or altered by these failing test runs.

## 18 December 2026 — CSE resolver line-break correction

The CSE resolver migration initially retained three literal newline escapes in Python expressions and two in the workflow YAML. CI caught these before the CSE importer executed. The actual line breaks are now restored; the intentional `\\n` in the GitHub output writer remains an escaped newline string. The CSE cohort data were not modified by the failed test.

## 18 December 2026 — CSE resolver compatibility after OGD metadata schema change

The first combined test run found that the separate CSE resolver imported the shared OGD metadata dictionary but still expected the retired `source_dataset_date` key. The CSE candidate resolver, its offline regression test and workflow summary are now migrated to the explicit `source_api_updated_at` and `source_data_cutoff_as_published` fields. The CSE 217-name cohort remains separate from the SEBI 70-name cohort and no candidate results are promoted to verified identities.

## 18 December 2026 — second CI formatting fix

The follow-up CI exposed two remaining newline-escaping defects: the GitHub step-output writer's intended escaped newline was converted into a physical line break inside an f-string, and the OGD workflow status dictionary retained a literal `\\n` between two properties. Both are corrected in this commit. The workflow has not yet completed validation; the next CI run is the acceptance check.

## 18 December 2026 — final Python source formatting correction

The previous formatting correction did not convert all three literal escaped newline sequences in the importer. The source file has now been normalized to real line breaks, and the regression test no longer references the retired `source_dataset_date` key. CI had caught the compile failure before the importer could run; no source data was changed by the failed run.

## 18 December 2026 — OGD source timestamp provenance correction

The importer previously stored the API response's `updated_date` under `source_dataset_date`, which could be mistaken for the underlying company-record vintage. The official OGD resource page separately states that its data are up to 03-Nov-2023, while the API/catalogue metadata timestamp is 13-Oct-2026. The importer and candidate schema now distinguish `source_api_updated_at` from `source_data_cutoff_as_published` (2023-11-03 as displayed on the resource page at this review). All 70 persisted candidate rows were migrated without changing their issuer match classifications. The current status manifest preserves the last actual issuer-query success (run 50084914535; one issuer queried) rather than later no-op run timestamps.

Source: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data

## 18 December 2026 — OGD workflow diagnosis and truthful checkpoint accounting

### Repository and run verification
- Latest `main` inspected before edit: `7b8aa2fedfa38ba848c9957d8b253cc87bb2d489`.
- Completed scheduled run inspected: [50185349921](https://github.com/ashubagri/Varta/actions/runs/50185349921), conclusion `success`; authenticated preflight and importer steps both passed.
- Job log shows `0` issuer rows processed because all 70 input IDs were already checkpointed. This was an intentional resume no-op, not a fresh OGD data refresh.
- The old workflow incorrectly called this `success`, advanced `last_successful_sync_utc`, and zeroed candidate-class counts whenever the CSV did not change. This made status misleading.

### Coherent corrections in this batch
- OGD workflow now distinguishes `success_noop_all_issuers_checkpointed` from a fresh successful issuer-query run.
- A no-op no longer advances `last_successful_sync_utc`.
- Candidate class counts are calculated from the full persisted CSV every run, not only from changed rows.
- Added a regression test to guard all three behaviours.
- Corrected the CSE workflow schedule comment: minute 37 UTC is 13:07 IST.

### Source and access findings
- Official OGD catalogue metadata showed 13-Oct-2026 update; the underlying RoC-wise resource page says its data are only up to 03-Nov-2023. Do not treat catalogue update time as source data vintage.
- The official MCA CDM Company Master page currently presents CAPTCHA-protected export controls. No CAPTCHA or access-control bypass was attempted; a national snapshot cannot be imported until a lawful export/API response, schema, paging semantics and licence are obtained.
- MCA's 20-Nov-2026 Data Framework classifies IEPF-2 Corporate Entity and Compliance Master and investor-wise IEPF-4 as CAT-3 restricted. VARTA must not bulk ingest either dataset or any investor-level personal data.

### Coverage and limitations
- Persisted SEBI 1999 starter cohort candidate file: 70 rows; candidates are not legally verified issuer identities.
- Annual-report work queue: 350 issuer-year rows; most remain unchecked.
- IEPF work queue: 140 checks (70 IEPF-2 + 70 IEPF-4); issuer-specific original filing confirmations remain unverified.
- Historical BSE/NSE/regional exchange lifecycle, corporate-action wealth chain, successor-security mapping and issuer-specific RTA routing still require primary evidence.
- No national coverage or project completion is claimed.

### Handoff
- Files changed: `.github/workflows/ogd-company-master-sync.yml`, `tools/test_import_ogd_company_master.py`, `.github/workflows/mca-cse-ogd-issuer-research.yml`, `data/forgotten-shareholders/national-issuer-import-runbook.md`, `data/forgotten-shareholders/progress-log.md`.
- Latest commit and validation state to be filled after push/CI verification.
- Next batch: inspect the 217-name CSE resolver run and its checkpoint; then select actual issuer annual reports from primary BSE/NSE/issuer archives, preserving source/page/date/hash and updating disjoint research files only.
- In-flight ownership: no local/device-only work is authoritative; GitHub `main` remains the handoff point.



## 17 December 2026 — final same-day register reconciliation after VFS-0027 annual-report review
- Recounted the live `issuer-year-coverage.csv` directly: 350 rows, 14 reviewed, 5 access-restricted and 331 not yet checked (336 not reviewed). The 14 reviewed rows are five Charms Industries, five Interactive Financial Services, three Front Line Financial Services and one Hi-Tech Winding Systems / Gujarat Winding Systems FY2024-25 report.
- Recounted `iepf-issuer-filing-index.csv`: 140 rows, exactly 70 IEPF-2 and 70 IEPF-4; all 140 still say no issuer-specific original filing captured. Recounted `iepf-public-disclosures.csv`: 8 issuer-level disclosures. These are not original MCA filing confirmations.
- Reviewed the BSE-filed FY2024-25 annual report for VFS-0027; source and period-specific findings are recorded in the completion audit and issuer-year register. No IEPF filing status, present RTA mandate, or shareholder entitlement is inferred.
- Structural CSV check: issuer-year 350×12, IEPF queue 140×16, public disclosure 8×10, company-history events 31×20; zero malformed row widths in these four files.
- The main-branch site-check run after the IEPF search/dashboard commits was cancelled by a later push because the workflow concurrency group uses `cancel-in-progress: true`. Do not claim a fresh passing main-branch CI or Pages deployment until a stable commit finishes checks. PR #44's separate site-check passed, but that is not validation of the latest main commit.
# VARTA Forgotten Shareholders — progress log

## 17 December 2026 — Front Line annual-report batch and dashboard reconciliation

### Live default-branch counts after the latest research commits
- Annual-report workqueue: 350 rows; 13 marked reviewed, 5 access-restricted and 332 not yet checked. Therefore 337 rows are not reviewed. The 13 reviewed rows comprise five Charms Industries years, five Interactive Financial Services years and three Front Line Financial Services years (FY2022-23 to FY2024-25).
- IEPF-2/IEPF-4 issuer/form workqueue: 140 rows; original issuer-specific MCA filing history remains unverified in the index.
- Public issuer-level IEPF disclosure register: 7 rows, including three Front Line Financial Services annual-report disclosures added on 17-Dec-2026. These do not establish original MCA IEPF-2/4 filings.
- Issuer verification register: 123 evidence observations; historical listing evidence: 62 rows; issuer security history: 99 rows; issuer identity evidence: 101 rows; company-history events: 31; normalized exchange lifecycle feed: 22 events across 6 issuers; CSE notice research queue: 217 rows. These are evidence/lead counts, not unique verified issuers or complete national coverage.
- OGD sync status remains unsuccessful/partial: 60 candidate rows, 0 issuer rows processed in the last run, 2 API-error rows, no successful sync timestamp. The official resource vintage is up to 03-Nov-2023; catalogue metadata update date is not the data vintage.

### Additional research and product changes
- Reviewed Front Line Financial Services Limited annual reports FY2022-23, FY2023-24 and FY2024-25. The coverage register records the source URLs, filing dates, CIN, report sections, RTA observations, dividend/IEPF statements and limitations. The three public issuer-level disclosures were added to `iepf-public-disclosures.csv`.
- Updated the public platform dashboard to show 13 reviewed, 5 restricted, 332 not yet checked, 337 not reviewed, and 7 issuer-level IEPF disclosures. The dashboard also now shows the 17-Dec issuer/security/evidence-register counts.
- Earlier in this execution, refreshed Hindi and Marwari IEPF guidance for SEBI's 30-Jan-2026 direct-credit circular (effective 02-Apr-2026) and added a regression test for the LOC removal, DP-attested CML requirement and distinction from IEPF-5 claims.
- Main-branch research commits include `171d4c169afc0fa23a3b83b8576c07aa7b6a8216` (Front Line annual-report reviews), `9a9d18bf0aced18316fc689573c5f138abb11ffe` (public issuer-level disclosure index), and `d4a1946a9f924a9d11aa6f7f8d95b873f573ddf8` (dashboard coverage reconciliation).

### Release and completion status
- The site-check run observed for the preceding main commit was queued; no workflow run was returned for the latest documentation/data commits when checked. A fresh CI result and live Pages deployment are therefore not claimed.
- The project remains incomplete nationally. The 337 unreviewed annual-report rows, all 140 original IEPF filing-history checks, the partial 70-name MCA candidate resolution, and issuer-by-issuer primary exchange/security/successor reconciliation remain open.
- The current dashboard is intentionally explicit about the above coverage and does not equate a queue entry, annual-report statement, public disclosure or current ISIN observation with an original MCA filing or shareholder entitlement.


## 17 December 2026 — SEBI claimant guidance refresh and live-state verification

### Current repository state checked
- Repository: `ashubagri/Varta`, default branch `main`; write access confirmed.
- Live annual-report workqueue: 350 issuer-year rows. The repository's 17-Dec coverage audit records 10 reviewed, 5 access-restricted and 335 not yet checked (340 not reviewed).
- Live IEPF-2/IEPF-4 workqueue: 140 rows; no issuer-specific original MCA filing-history record is verified in the index.
- Live public issuer-level IEPF evidence register: 12 rows. These are issuer disclosures and source indexes, not investor-level IEPF-4 data or proof of all MCA filing histories.
- Live OGD status manifest still records a failed/cancelled import after successful preflight: 60 candidate rows, 0 issuer rows processed in the last run, partial checkpoint, 2 API-error rows, and no successful sync timestamp. The 60 rows are candidate matches for the 70-name starter cohort, not a national company-master import.
- The latest site-check run observed for the preceding main commit was queued; the three guidance/test commits below returned no associated push workflow runs when checked. No fresh CI or Pages deployment is claimed here.

### Work completed in this execution
- Updated `iepf-5-guide-hindi.html` and `iepf-5-guide-marwari.html` to include SEBI Circular HO/38/13/(3)2026-MIRSD-POD/I/3763/2026 dated 30-Jan-2026: from 02-Apr-2026, the LOC step is removed for the covered investor-service requests and issuer/RTA direct credit to the investor's demat account follows due diligence.
- Added the circular's latest DP-attested Client Master List requirement (not older than two months), advised claimants to obtain the current issuer/RTA ISR and DCRF checklist, and preserved the distinction between ordinary issuer/RTA investor-service requests and IEPF-5 claims for assets already transferred to IEPF.
- Added a regression test requiring both language guides to cite the official circular and retain the relevant CML, effective-date and IEPF-5 distinctions.
- GitHub commits: `6746b9d8abd2a109adcfd546a841ab17a8782413` (Hindi guide), `2b7f8b0facee6d1e0d3d70087adce28e1bb5450d` (Marwari guide), `b6d8c717ccae6ed0ed1c5462169e2de1ee7bd10f` (regression test).

### Primary source used
- SEBI circular dated 30-Jan-2026: https://www.sebi.gov.in/legal/circulars/jan-2026/ease-of-doing-investment-and-ease-of-doing-business-doing-away-with-requirement-of-issuance-of-letter-of-confirmation-loc-and-to-effect-direct-credit-of-securities-in-dematerialisation-account-o-_99421.html
- SEBI Investor Service Request FAQ, January 2026: https://www.sebi.gov.in/sebi_data/faqfiles/jan-2026/1767611333081.pdf

### Remaining completion blockers — unchanged
1. 340 annual-report issuer-year rows are not reviewed; only actual opened and reviewed reports can be marked reviewed.
2. All 140 IEPF-2/IEPF-4 original filing-history checks remain unverified in the public index. Restricted investor-level data must not be bulk-accessed or published.
3. The 70-name cohort's legal identities, exchange histories and successor-security links still require issuer-by-issuer primary reconciliation; additional CSE/NSE/BSE workqueues are leads, not completed national coverage.
4. The OGD import must complete with validated source vintage, row count, schema, duplicate and checksum controls before any national-import claim.
5. Re-run site checks and verify the live Pages deployment after the latest commits.

This execution improves claimant guidance and adds a regression guard; it does not complete the national issuer database or the 490 annual-report/IEPF checks.


## 13 December 2026 — repository audit and work queue reconciliation

### Core research register audit
Live default-branch CSVs were fetched directly from `ashubagri/Varta` and row-counted on this date.

| Register | Live rows | Verified/completed in this audit | Remaining / limitation |
|---|---:|---:|---|
| Annual-report issuer-period coverage | 350 | 10 marked as reviewed | 340 not yet reviewed |
| IEPF issuer filing index | 140 | 0 issuer-specific original IEPF-2/IEPF-4 filing records captured | 140 checks remain unverified; 70 IEPF-2 + 70 IEPF-4 |
| Issuer identity register | 70 | 70 issuer records present and retained for reconciliation | Presence of a row is not identity verification; CIN/ISIN/exchange/security continuity still requires issuer-specific primary evidence |

Annual-report review count is based only on rows whose `annual_report_status` begins `Reviewed`; merely located documents are not counted as reviewed. IEPF filing status is not treated as “not filed” when the record is simply absent. Restricted investor-wise IEPF data is not to be copied into VARTA.

### Research completed in this run
- Re-fetched and reconciled the three live CSV registers; no register rows were changed because this run did not complete new issuer-period source verification.
- Confirmed the current work queue remains 350 annual-report periods, with 10 reviewed and 340 pending.
- Confirmed 140 issuer/form checks remain in the IEPF index (70 IEPF-2, 70 IEPF-4); no issuer-specific original filing record is captured in this register snapshot.
- Confirmed 70 issuer identity records exist. A register entry is not proof that the legal entity, ISIN, exchange listing, delisting, or security continuity has been fully reconciled.
- Checked the repository's commercial workstream directory: customer-discovery guide, prospect research list, outreach drafts, pilot description and ACME internal methodology sample exist. Their existence is not evidence of interviews, enquiries, paid pilot acceptance or revenue.

### Commercial workstream
- Qualified prospects researched in the existing prospect list: 25 directory/research leads (not qualified demand and not interviews).
- Outreach drafts: prepared, not sent.
- Genuine professional interviews evidenced in repository: 0 of 5 target.
- Investor interviews evidenced: 0 of 5 target.
- Enquiries, accepted paid pilots, paying customers and revenue: 0.
- No outreach, forms, account registrations or paid activity was initiated. IEPFA claim filing and ordinary government/self-help information remain free.

### Product and release gates
The expanded VARTA value proposition was previously committed to the public forgotten-shareholders page and platform roadmap. This audit did not establish a new end-to-end functional test of the integrated Old Shares Problem Solver. No deployment or GitLab mirror success is claimed in this entry.

### Blockers and next priority
1. Complete the 340 outstanding annual-report period reviews with primary issuer reports and exact page/section evidence.
2. Verify the 140 IEPF-2/IEPF-4 issuer/form checks from permitted issuer-level/public evidence; distinguish restricted access, unavailable public records and confirmed filing evidence.
3. Reconcile all 70 issuer identities against MCA legal identity/name history, SEBI/depository ISIN evidence and BSE/NSE historical security records; obtain primary delisting/suspension orders where applicable.
4. Continue the free, privacy-first problem-solver only with source-backed route rules and browser-local inputs; do not collect investor identifiers or certificate images.
5. Begin commercial validation only through real interviews; the existing 25-name list is a research lead list, not demand.

### Files changed
- `data/forgotten-shareholders/progress-log.md` (this entry)

### Commit and workflow
- Commit: recorded in the GitHub commit history for this file.
- CI/Pages deployment: not checked in this run.
- GitLab mirror: not checked in this run.

## 13 December 2026 — ACME issuer-period triage and CIN conflict surfaced

### Live register reconciliation
The default-branch registers were re-fetched after the previous commit; counts below are calculated from the current CSV rows, not copied from an earlier snapshot.

| Register | Live rows | Verified/reviewed | Outstanding |
|---|---:|---:|---:|
| Annual-report issuer-period coverage | 350 | 10 actual annual reports reviewed | 340 not reviewed (335 not yet checked; 5 access-restricted / MCA login or paid public-document retrieval required) |
| IEPF issuer/form workqueue | 140 | 0 issuer-specific original MCA IEPF-2/IEPF-4 filing-history records verified in this queue | 140 unverified (70 IEPF-2 + 70 IEPF-4) |
| Issuer identity register | 70 | 70 rows present; no aggregate claim of 70 verified identities | 70 require reconciliation to primary CIN/ISIN/exchange/security evidence |

The five access-restricted annual-report rows are ACME SPINNERS LTD. FY2021-22 through FY2025-26. No actual annual report was retrieved or reviewed for those periods; the five rows are not counted among the 10 reviewed. The company appears in official MCA company-name and Karnataka defaulters lists, and a Lok Sabha committee report records the exact issuer name and 04-Jun-1992 incorporation date. No exchange-hosted annual-report route was established. MCA public-document access is the next lawful route; absence of a free report is not evidence that the report was not filed.

### Core research completed
- Completed issuer-specific source triage for VFS-0001 ACME SPINNERS LTD. across its five pending financial-year rows. The five rows now explicitly record the public-document access limitation and source trail; they remain unreviewed.
- Identified a material CIN-prefix conflict: the MCA-hosted company-name PDF prints L01711KA1992PLC013218, while secondary MCA-derived profiles report U01711KA1992PLC013218. The L/U prefix is material to listing status. Neither version has been selected as correct; no historic exchange/security link is inferred. Current MCA master data and certified historical CIN/name evidence are required.
- Added the MCA and parliamentary source evidence to the issuer identity evidence register and updated VFS-0001's identity status to conflicting pending primary reconciliation.
- No IEPF-2/IEPF-4 filing status was changed: CAT-3 access restrictions and absence of public original filing evidence do not establish “not filed.”
- No annual report was counted as newly reviewed in this run.

### Commercial workstream
- No new customer interview, enquiry, accepted paid pilot, customer payment or revenue evidence was recorded. Verified interviews: 0/5 investors and 0/5 CA/CS/legal professionals; paid pilots: 0; revenue: ₹0.
- No outreach was sent, no accounts registered and no costs incurred. Public directory leads and sample reports are not treated as demand.

### Files changed
- `data/forgotten-shareholders/issuer-year-coverage.csv` — five ACME rows annotated as access-limited, not reviewed.
- `data/forgotten-shareholders/issuer-verification-register.csv` — VFS-0001 CIN conflict and next verification action recorded.
- `data/forgotten-shareholders/issuer-identity-evidence.csv` — official company-name/company-number and Lok Sabha evidence added with limitations.
- `data/forgotten-shareholders/progress-log.md` — this dated audit entry.

### Blockers and release status
- MCA public-document access/login/payment is required to retrieve the unlisted issuer's underlying annual-report filings; no access was attempted or bypassed.
- Current primary MCA master-data extract and certified historical CIN/name record for ACME are not in the public evidence bundle; the L/U conflict remains unresolved.
- No new workflow/deployment result is asserted in this entry. Pages deployment and GitLab mirror must be checked against the final commit before release is described as deployed.
- No product feature, research queue, customer validation, sale or revenue is complete merely because a record or workflow exists.

### Commit references for this run
- Annual-report coverage annotation commit: `4abccf60f01106ddb8718028b27bcd3c311bbd54`.
- VFS-0001 identity conflict annotation commit: `de6ee4ee54e059be0ed9d6c39b9a47a6489b4462`.
- Primary-source identity evidence commit: `80232df8b9707fc2fb7d2087bb0beabbc20bdff1`.
- This progress-log update is committed separately after those three data commits.

## 13 December 2026 — multi-source expansion: ACE Laboratories / CSE scrip 11064

- Added issuer lead `VFS-0071` outside the original 70-company starter cohort, supported by CSE's official listed-company disclosure page, current CSE company database and the CSE 23-Mar-2023 Rule 21(2)(b) notice.
- CSE profile page reports initial listing 21-Oct-1993 and trading status SUSPENDED. Current CSE database reports listing 19-Oct-1993 and status De-listed. The 2023 notice includes exact issuer name and scrip 11064 at serial 1. These are preserved as separate observations; no effective individual delisting date is inferred.
- Added `HLE-0005` and `SEC-0016`. CIN is not supplied by CSE (profile says NA); legal identity, other-exchange continuity, ISIN, current legal status, RTA and successor remain unresolved.
- Validation performed before commit: identifiers were checked against current register maxima (VFS-0070, HLE-0004, SEC-0015); new identifiers are sequential and unique. Full CSV structural validation and post-commit re-fetch are required before treating this change as complete.
- Annual-report queue remains 350 periods / original 70 issuers; this expansion is not counted as a report review.
- Primary sources: https://www.cse-india.com/listi/company (scrip 11064); https://www.cse-india.com/listi/database (scrip 011064); https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 (serial 1).

## 13 December 2026 — CSE issuer-profile reconciliation: A R M Polymers Ltd (scrip 11077)

### Research completed
- Added issuer lead VFS-0072 for A R M POLYMERS LTD from three primary CSE records: listed-company profile, current company database and the 23-Mar-2023 Rule 21(2)(b) delisting notice.
- CSE profile reports initial listing 07-Aug-1994, trading status SUSPENDED, paid-up capital Rs.44,055,000 and registered office at 31 KM Stone, Sanand-Viramgam Highway, Village Iyava, Taluka Sanand, Ahmedabad, Gujarat.
- CSE company database reports scrip 011077, listing date 1994-08-05, status De-listed, same paid-up capital and directors Sanjay Seth, Anil Goenka and Rajat Poddar. The 2023 notice includes exact name/scrip at serial 2.
- Preserved the two-day listing-date discrepancy and conflicting SUSPENDED/De-listed labels. The notice says the companies are being delisted; it does not establish the individual effective delisting date. CSE profile does not supply a CIN. No legal entity, other-exchange security, ISIN, current legal status, RTA, successor or holder entitlement is inferred.

### Files changed
- `data/forgotten-shareholders/issuer-verification-register.csv` — VFS-0072.
- `data/forgotten-shareholders/historical-listing-evidence.csv` — HLE-0006.
- `data/forgotten-shareholders/issuer-security-history.csv` — SEC-0017.
- `data/forgotten-shareholders/progress-log.md` — this entry.

### Live register counts before this addition
- Annual-report issuer-period coverage: 350 rows; 10 reviewed; 340 not reviewed. No new annual report was reviewed.
- IEPF issuer/form queue: 140 rows; 70 IEPF-2 and 70 IEPF-4; original issuer-specific filing checks remain unverified in the current evidence bundle.
- Issuer verification register: 71 rows before this addition; 72 after this addition. The 70 original cohort identities remain subject to reconciliation; VFS-0071 and VFS-0072 are additional CSE notice leads, not fully verified legal histories.
- Historical listing evidence: 5 rows before this addition; 6 after.
- Security history: 16 records before this addition; 17 after.
- CSE Rule 21(2)(b) notice register: 217 rows; unchanged.

### Commercial workstream
- No new interviews, enquiries, accepted paid pilots or payments evidenced. Interviews: 0/5 investors and 0/5 professionals; paid pilots 0; revenue ₹0. No outreach sent and no costs incurred.

### Validation and blockers
- Source content and row append were prepared from official CSE primary pages and notice. Post-commit re-fetch and full CSV parser validation are required before treating the records as validated.
- Remaining: MCA legal identity/CIN history; operative individual CSE delisting implementation; cross-exchange admission and ISIN; RTA/dividend route; current legal status and corporate events.
- Annual report retrieval remains issuer-period work; restricted or unavailable records are not labelled not filed.
- Pages deployment, Actions result and GitLab mirror are not yet verified for the resulting commits.

### Primary sources
- CSE listed-company profile: https://www.cse-india.com/listi/company (scrip 11077).
- CSE company database: https://www.cse-india.com/listi/database (scrip 011077).
- CSE notice CSE/LD/15801/2023, 23-Mar-2023, serial 2: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1

### Post-commit validation addendum — A R M Polymers and live queue reconciliation (13 December 2026)

- Re-fetched all four changed files from GitHub after the commits. CSV parser validation passed: issuer verification register 72 data rows / 16 columns; historical listing evidence 6 rows / 27 columns; security history 17 rows / 14 columns. Every row has the header's field count and first-column identifiers are unique in all three registers.
- The CSE notice register remains 217 rows. The annual-report queue remains 350 rows; 10 are marked Reviewed and 340 are not. Its first-column identifier is not unique by design (one issuer has multiple financial-year periods); issuer + financial year is the correct composite key.
- The actual IEPF workqueue `iepf-issuer-filing-index.csv` contains 140 data rows, with 70 IEPF-2 and 70 IEPF-4 rows. All 140 remain marked not verified in this queue; this is not a finding that issuers did not file. Restricted investor-wise data remains excluded.
- GitHub Actions created two push workflows for the progress-log commit: VARTA site checks run 1097 and GitHub-to-GitLab mirror run 1223. At inspection both were queued; no successful test, Pages deployment or mirror sync is yet confirmed. Combined commit status returned no status checks. Pages URLs were not independently fetchable in this check.
- Remaining blocker for VFS-0072: MCA legal CIN/name history, operative individual CSE delisting implementation, later exchange/ISIN link, current legal status and RTA/dividend route. The CSE profile/database conflict is preserved, not resolved.
### Workflow follow-up — 13 December 2026

- GitHub Actions run 1223, “Mirror GitHub repository to GitLab”, completed successfully. Its mirror job reports all steps completed successfully, including authentication configuration and mirroring all branches and tags. This confirms the mirror workflow completed for the CSE data commits that triggered it.
- GitHub Actions run 1097, “VARTA site checks”, remains in progress. HTML/local-link validation completed successfully; browser dependency installation is in progress and mobile/tablet browser tests have not yet run. No final site-check or deployment conclusion is asserted.
- The 140-row IEPF workqueue was checked using the correct `issuer_filing_status` field: 140 rows, all 140 explicitly marked “Not verified; no issuer-specific original filing captured” (70 IEPF-2 and 70 IEPF-4). This is a VARTA evidence-capture status, not proof of non-filing.


## 13 December 2026 — CSE issuer and historical name-link research: ABNER PHARMACEUTICALS LTD (scrip 11160)

- Added VFS-0073 after matching exact issuer name/scrip across the CSE 23-Mar-2023 Rule 21(2)(b) notice (serial 3) and CSE company database (scrip 011160). CSE database reports listing date 1987-05-02, paid-up capital Rs.56,800,000 and status De-listed; no individual effective delisting date is inferred.
- SEBI Annexure 5 lists exact issuer name ABNER PHARMACEUTICALS LTD at serial 779 in a list dated 26-Dec-2001. This is a dated regulatory name record, not proof of a particular exchange admission or entitlement.
- A 2026 NSDL-related notice index identifies GENOMICS BIOTECH LTD as formerly ABNER PHARMACEUTICALS LTD in a notice about long-pending demat requests and registrar non-response. A secondary MCA-derived directory reports candidate CIN U24231DL1986PLC024162 and the former-name link. Both remain leads pending the original NSDL notice and MCA-certified master/name history.
- No ISIN, BSE/NSE scrip, current legal status, RTA continuity or individual entitlement has been established.

Files changed: issuer-verification-register.csv (VFS-0073); historical-listing-evidence.csv (HLE-0007); issuer-security-history.csv (SEC-0018); progress-log.md.

Live counts before append, re-fetched from main: annual-report coverage 350 (10 reviewed, 340 not reviewed); IEPF queue 140 (70 IEPF-2, 70 IEPF-4; all evidence-capture statuses unverified, not a finding of non-filing); issuer verification 72 rows (70 original identities still require reconciliation; two added CSE leads); historical listing evidence 6; security history 17; CSE notice 217. After append: issuer register 73, listing evidence 7, security history 18.

Commercial validation unchanged: investor interviews 0/5; professional interviews 0/5; paid pilots 0; revenue Rs.0; no outreach sent and no costs incurred.

Pre-commit CSV parser checks: issuer register 73 rows/16 columns; historical listing evidence 7/27; security history 18/14; all row widths and unique first-column IDs passed. Remaining blockers: MCA-certified name/CIN history, original NSDL notice, current RTA/depository and ISIN, and operative individual CSE delisting implementation. No annual report or IEPF filing was newly verified.

Sources: https://www.cse-india.com/listi/database/20 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.sebi.gov.in/sebi_data/commondocs/mcannA_p.pdf#page=24 ; https://watchoutinvestors.com/regu_orders.asp?currentPage=14&indicted_by=NSDL&type=C ; https://www.zaubacorp.com/GENOMICS-BIOTECH-LIMITED-U24231DL1986PLC024162


### Primary-source confirmation addendum — ABNER / GENOMICS (13 December 2026)

- Located the official NSDL May-2001 publication, *Demat by NSDL*, page 5. Its “List of Companies That Have Changed Names” explicitly maps Abner Pharmaceuticals Limited to Genomics Biotech Limited and gives ISIN INE974A01018.
- Located the official MCA 1986 registration list, page 93, which records GENOMICS BIOTECH LIMITED, CIN U24231DL1986PLC024162, registered 08-May-1986.
- These primary records upgrade the legal name/CIN and NSDL ISIN lineage from a secondary lead to primary-source-supported. The CSE record separately identifies ABNER PHARMACEUTICALS LTD, scrip 11160, listing date 02-May-1987 and status De-listed. The exact bridge between CSE scrip/physical certificates and NSDL ISIN INE974A01018 still requires issuer/RTA/depository confirmation; no certificate-level continuity or holder entitlement is claimed.
- Updated VFS-0073, HLE-0007 and SEC-0018 with primary sources and the narrower remaining uncertainty. MCA and NSDL sources: https://www.mca.gov.in/Ministry/pdf/llpreg_1986.pdf#page=93 ; https://nsdl.co.in/downloadables/may-2001.pdf#page=5


## 13 December 2026 — Aircommand Airtechnics cross-exchange evidence (CSE scrip 11086)

- Added VFS-0074 / HLE-0008 / SEC-0019 after matching the exact issuer name and CSE scrip 11086 in the official CSE company database and 23-Mar-2023 Rule 21(2)(b) notice (serial 4). CSE database reports listing date 13-Aug-1993 and status De-listed.
- Located an official Delhi Stock Exchange suspended-company list (as at 29-Oct-2012) that separately records AIRCOMMAND AIRTECHNICS LTD, file/code 6406, suspension date 04-Mar-2002. The CSE and DSE identifiers are deliberately kept distinct; no security equivalence is inferred.
- SEBI Adjudication Order Order/AA/AR/2019-20/5568 dated 19-Nov-2019 identifies Aircommand Airtechnics Limited. Paras 11–16 record 17 complaints disposed and none pending at the time of that order. This is a time-bounded grievance proceeding, not evidence of current status or holder entitlement.
- Primary sources: https://www.cse-india.com/listi/database/30 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.dseindia.org.in/suspended.pdf#page=1 ; https://www.sebi.gov.in/sebi_data/attachdocs/nov-2019/1574163109822.pdf#page=1
- Unresolved: MCA CIN/name history, CSE/DSE security-class equivalence, ISIN/depository mapping, operative CSE delisting implementation, current legal status and RTA/investor route.
- Annual-report, IEPF and identity cohort counts were not changed in this issuer research unit; no annual report or IEPF filing was newly verified. Existing latest audit baseline remains 10/350 reviewed, 340 pending; 140 issuer/form checks unverified; 70 original cohort identity records still require reconciliation. Recalculate from live files on next audit.
- Commercial evidence unchanged: no verified interviews, paid pilots or revenue; no outreach sent.
- Files changed: issuer-verification-register.csv (VFS-0074); historical-listing-evidence.csv (HLE-0008); issuer-security-history.csv (SEC-0019); progress-log.md.
- Validation: append-only records; subsequent re-fetch and structural CSV/unique-key validation required before declaring validated.
- Next: obtain primary MCA and depository/RTA crosswalk for Aircommand; then continue CSE notice issuer sequence. Site QA, deployment and mirror must be checked against returned workflow results, not assumed.


## 13 December 2026 — CSE notice issuer 5: ALEXCON EXTRUSIONS LTD (scrip 11186)

- Inspected the live main-branch progress log and the issuer/listing/security ledgers before this research unit. The next CSE 217-notice entry after Aircommand is Alexcon Extrusions Ltd, serial 5, scrip 11186.
- Official CSE company database entry (page 30) reports exact name ALEXCON EXTRUSIONS LTD, scrip 011186, listing date 1991-12-27, status De-listed and paid-up capital Rs.72,951,000. The CSE notice CSE/LD/15801/2023 dated 23-Mar-2023 includes exact scrip/name at serial 5.
- SEBI Order WTM/RKA/EFD/DRA II/57/2016 dated 31-May-2016 is expressly in respect of Alexcon Extrusions Limited. It records a restraint/prohibition on market access and dealing until SCORES authentication and resolution of pending investor grievances. This is a time-bound regulatory direction; it does not establish present company status or investor entitlement. MSEI Circular 4216/2016 independently summarises the order.
- Two secondary company directories surfaced materially conflicting CIN candidates/jurisdictions (Maharashtra U27200MH1991PLC062736 and Delhi U27310DL1988PLC033209). Neither is accepted as identity evidence. No CIN, BSE/ISIN continuity, current RTA or present legal status is asserted.
- Files changed: issuer-verification-register.csv (VFS-0075); historical-listing-evidence.csv (HLE-0009); issuer-security-history.csv (SEC-0020); progress-log.md.
- Live research baseline from current registers before append: annual-report periods 350 (10 reviewed; 340 not reviewed); IEPF workqueue 140 (70 IEPF-2 and 70 IEPF-4, none issuer-specifically verified in that queue); original identity cohort 70 still requires reconciliation. Added one CSE issuer lead; this is not a completed issuer history or annual-report review.
- Commercial evidence unchanged: investor interviews 0/5; CA/CS/legal interviews 0/5; paid pilots 0; revenue Rs.0; no outreach sent.
- Validation: new CSV rows match current header widths (16, 27, 14) and use new sequential IDs. Post-commit re-fetch and duplicate/row-width checks remain required. No deployment or mirror claim is made until workflow results return.
- Next: resolve CIN via MCA primary master/certified history; verify any BSE code 522114 and ISIN against BSE/SEBI primary records; obtain RTA/depository continuity and current legal status.
- Sources: https://www.cse-india.com/listi/database/30 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.sebi.gov.in/sebi_data/attachdocs/1464697350433.pdf#page=1 ; https://www.msei.in/SX-Content/Circulars/2016/June/Circular-4216.pdf#page=1


## 13 December 2026 — CSE notice issuer 6: ANAND COTSPIN LTD (scrip 11095)

- Added VFS-0076 / HLE-0010 / SEC-0021 after matching the exact company name and scrip in CSE's 23-Mar-2023 Rule 21(2)(b) notice (serial 6), CSE listed-company profile and current CSE company database.
- CSE profile page 100 reports initial listing 21-Aug-1994; CSE database page 100 reports 19-Aug-1994, status De-listed and paid-up capital Rs.70,000,000. Preserve the two-day listing-date discrepancy; no effective delisting date inferred.
- Official SEBI ISIN directory alphabetical page A lists ANAND COTSPIN LTD, equity fully paid-up, ISIN INE532301012, status Active. This is a separate directory observation only. No BSE/depository/RTA source yet links CSE scrip 11095 or old physical certificates to this ISIN.
- A secondary directory suggests CIN L17119GJ1991PLC016176 and status Under Liquidation. Neither is accepted as verified: no primary MCA master-data extract, certified name history, NCLT order or official liquidator record was captured.
- Files changed: issuer-verification-register.csv (VFS-0076); historical-listing-evidence.csv (HLE-0010); issuer-security-history.csv (SEC-0021); progress-log.md.
- Pre-append live counts: 75 / 9 / 20. Post-append expected counts: 76 / 10 / 21. CSV headers: 16 / 27 / 14 fields. New data rows use sequential unique IDs. Post-commit re-fetch and full structural validation are being completed separately.
- Annual-report queue and IEPF workqueue were not changed or newly reviewed. Last recorded baseline remains 350 annual-report periods (10 reviewed, 340 pending) and 140 IEPF issuer/form checks (70 each form; none issuer-specifically verified in that queue). The 70 original identity cohort remains under reconciliation. These figures are not presented as newly re-audited in this unit.
- This is one additional CSE issuer research record, not a fully verified issuer history. No annual report or IEPF filing was newly verified. Commercial evidence remains investor interviews 0/5, professional interviews 0/5, paid pilots 0, revenue Rs.0; no outreach sent.
- Sources: https://www.cse-india.com/listi/company/100 ; https://www.cse-india.com/listi/database/100 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.sebi.gov.in/isin/isin_a.html
- Next: obtain MCA primary CIN/name history and NCLT/liquidator status; obtain explicit BSE/NSDL/CDSL/RTA crosswalk for CSE scrip 11095 to INE532301012; then continue serial 7 ANKIT YARNS LTD.


## 13 December 2026 — CSE notice issuer 7: ANKIT YARNS LTD (scrip 11096)

- Re-fetched the default-branch progress log and all three issuer/security registers before research. The next CSE 217-notice entry after Anand Cotspin is Ankit Yarns Ltd, serial 7, scrip 11096.
- Official CSE profile (page 100) reports initial listing 03-Apr-1994 and trading status SUSPENDED. CSE company database (page 80) reports listing 1994-04-01, status De-listed and paid-up capital Rs.41,253,100. The two-day listing-date discrepancy and status-label difference are retained. The CSE 23-Mar-2023 Rule 21(2)(b) notice includes the exact issuer/scrip at serial 7.
- New official SEBI evidence dated 07-Dec-2026: Recovery Certificate 4382/2021 against Ankit Yarns Limited, drawn 17-Dec-2021 in a matter concerning failure to obtain SCORES authentication and redress investor grievances, was completed after payment of the amount due. This closes that recovery certificate only; it does not establish that all investor grievances were resolved, that shares were extinguished, or that any holder was paid.
- Secondary directories suggest CIN U17297MH1989PLC054572 and BSE code 514262, but no primary MCA master-data/name-history or original BSE/depository crosswalk was obtained. These are leads only and are not treated as verified legal identity/security continuity. No ISIN or RTA is asserted.
- Files changed: issuer-verification-register.csv (VFS-0077); historical-listing-evidence.csv (HLE-0011); issuer-security-history.csv (SEC-0022); progress-log.md.
- Pre-append register rows: issuer verification 76; historical listing evidence 10; security history 21. Expected post-append rows: 77 / 11 / 22. Headers remain 16 / 27 / 14 fields. This is one additional issuer evidence record, not a fully verified issuer history.
- Annual-report and IEPF queues were not re-audited or changed in this unit. Last live progress-log audit baseline remains 350 annual-report periods (10 reviewed; 340 not reviewed) and 140 IEPF issuer/form checks (70 each; no issuer-specific original filings verified in that queue). Refresh exact counts on the next run.
- No deployment, GitHub Actions, Pages or GitLab mirror success is claimed in this research entry.
- Sources: https://www.cse-india.com/listi/company/100 ; https://www.cse-india.com/listi/database/80 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.sebi.gov.in/sebi_data/attachdocs/dec-2026/1796638509964_1.pdf#page=1
- Next: obtain MCA-certified CIN/name history and primary BSE/depository evidence for the alleged BSE code 514262/ISIN; verify current legal status and RTA/investor route; then proceed to serial 8 ARIHANT THERMOWARE LTD.


## 13 December 2026 — CSE notice issuer 8: ARIHANT THERMOWARE LTD (scrip 11274)

- Inspected the live default-branch progress log and all three issuer/security registers before research. The next CSE 217-company notice entry after Ankit Yarns is serial 8, ARIHANT THERMOWARE LTD, scrip 11274.
- Official CSE company database page 110 reports scrip 011274, listing date 1994-09-28, status De-listed and paid-up capital Rs.91,587,000. The official 23-Mar-2023 Rule 21(2)(b) notice includes exact issuer/scrip at serial 8. CSE's separate Z-category delisting list also records scrip 11274 and an address in Vadodara.
- Cross-exchange observations are now recorded separately: Delhi Stock Exchange's official 04-Jan-2013 listed-company list includes ARIHANT THERMOWARE LTD, code 6929; DSE's official suspended-company list records code 6929 suspended 08-Jan-2002. This does not prove CSE and DSE codes refer to fungible or identical securities.
- SEBI's official ISIN directory lists ARIHANT THERMOWARE LIMITED, fully-paid equity ISIN INE006601012, status Active. The directory entry is not proof that CSE scrip 11274 or DSE code 6929 maps to that ISIN.
- MCA's official Form STK-5 public notice dated 04-Oct-2018 includes exact name ARIHANT THERMOWARE LIMITED and CIN U25200MH1987PLC045661. This is a public notice associated with proposed removal/strike-off process, not evidence that final strike-off occurred. Current MCA master data and final order/restoration status remain to be obtained.
- SEBI Order WTM/RKA/EFD/DRA II/119/2016 dated 26-Aug-2016 is in respect of Arihant Thermoware Limited. Paras 6–8 record 11 investor complaints pending as at 24-Aug-2016 and restrain the company from accessing the securities market or dealing in securities until it resolves all pending investor grievances. No later compliance/disposal record was captured; do not assume the restraint remains operative today or that grievances were resolved.

### Files changed
- issuer-verification-register.csv — VFS-0078.
- historical-listing-evidence.csv — HLE-0012.
- issuer-security-history.csv — SEC-0023.
- progress-log.md — this entry.

### Live register audit after changes
- Issuer verification register: 78 data rows; 16 columns; zero malformed-width rows; zero duplicate first-column IDs.
- Historical listing evidence: 12 data rows; 27 columns; zero malformed-width rows; zero duplicate first-column IDs.
- Issuer security history: 23 data rows; 14 columns; zero malformed-width rows; zero duplicate first-column IDs.
- New IDs VFS-0078 / HLE-0012 / SEC-0023 are sequential and unique. CSE notice register remains 217 entries; this is one additional issuer research record, not a fully verified issuer history.
- Annual-report and IEPF queues were not re-audited in this unit. The latest progress-log baseline remains 350 annual-report periods (10 reviewed, 340 not reviewed; 5 access-restricted) and 140 IEPF issuer/form rows (70 IEPF-2 + 70 IEPF-4, no issuer-specific original filing evidence captured in that workqueue). These are not newly refreshed counts.
- Files were fetched again from GitHub after the three data commits and parsed structurally; row-width and unique-ID checks passed. Progress log is committed separately; final re-fetch follows.

### Unresolved / next verification
- Retrieve current MCA master data and any final strike-off/restoration order for CIN U25200MH1987PLC045661.
- Obtain original exchange/depository/RTA evidence explicitly mapping or distinguishing CSE 11274, DSE 6929 and ISIN INE006601012.
- Locate post-26-Aug-2016 SEBI compliance/disposal record and establish current RTA/investor-service route.
- No individual holder, folio, certificate, ownership or entitlement inference is made.
- Next CSE notice entry: serial 9, ASEAN INDUSTRIAL STRUCTURES LTD, scrip 11139.

### Release and operations status
- Expanded usable release target: 20–23 December 2026. Not yet acceptance-tested end-to-end across searchable issuer evidence, Old Shares Problem Solver and five feature user journeys; no completion percentage is assigned.
- Substantial verified release target: 10–24 January 2027. Historical issuer/security reconciliation, corporate-action logic, local OCR/privacy tests, mobile QA and deployment checks remain incomplete; no completion percentage is assigned.
- No GitHub Actions run, Pages deployment or GitLab mirror result is asserted for this commit until independently returned and checked.
- Sources: https://www.cse-india.com/listi/database/110 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.cse-india.com/upload/download/List%20of%20Z%20Category%20Companies%20to%20be%20delisted%20from%20CSE.html ; https://www.dseindia.org.in/list_of_companies.pdf#page=5 ; https://www.dseindia.org.in/suspended.pdf#page=3 ; https://www.sebi.gov.in/isin/isin_a.html ; https://www.sebi.gov.in/sebi_data/attachdocs/1472444029859.pdf#page=1 ; https://www.mca.gov.in/Ministry/pdf/PublicNoticeSTK5Mumbai_04102018.pdf#page=52

## 13 December 2026 — CSE notice issuer 9: ASEAN INDUSTRIAL STRUCTURES LTD (scrip 11139)

- Re-inspected the live default-branch progress log and all three issuer/security registers before research. Current register baseline before this unit: 78 issuer verification rows, 12 historical listing rows and 23 security-history rows. CSE notice cohort remains 217 entries.
- Official CSE notice dated 23-Mar-2023 includes ASEAN INDUSTRIAL STRUCTURES LTD, scrip 11139, at serial 9. CSE profile page 160 records initial listing 10-Jul-1996, trading status SUSPENDED, CIN NA and says the company is also listed on BSE. CSE database page 170 instead records listing 08-Jul-1996 and status De-listed; preserve both observations.
- Official MCA list of companies registered during 1994, page 131, records the exact company name, CIN L45201GJ1994PLC021580 and incorporation date 18-Mar-1994. This supports legal identity at incorporation, not current status.
- SEBI official ISIN directory lists ASEAN INDUSTRIAL STRUCTURES LIMITED as fully-paid equity, ISIN INE403501013, status Active. This is an exact-name directory observation, not proof that CSE scrip 11139 or any physical certificate maps to that ISIN. CSE profile's BSE venue statement is retained, but no BSE code/admission evidence was found in primary records. Secondary code 531935 remains only a lead and is not entered as verified.
- CSE Z-category delisting list independently includes scrip 11139 and a Vadodara address. No RTA, current MCA master status, later BSE history or depository crosswalk obtained.

### Files changed and validation
- issuer-verification-register.csv: VFS-0079.
- historical-listing-evidence.csv: HLE-0013.
- issuer-security-history.csv: SEC-0024.
- Initial CSV QA detected HLE-0013 had one missing field (26 versus 27 columns). Corrected by adding an explicit provisional verification-status field before committing progress. Final re-fetch/validation is required and recorded below.
- Annual-report and IEPF workqueues not re-audited in this unit; retain prior baseline only, not newly refreshed counts: 350 annual-report periods (10 reviewed; 340 not reviewed, including 5 restricted) and 140 IEPF issuer/form checks (70 each; no issuer-specific original filing evidence captured in that queue).

### Remaining verification
- Obtain current MCA master data/status and any name-change or legal-status event for CIN L45201GJ1994PLC021580.
- Retrieve BSE historical security master and official admission/delisting notices for the company; CSE profile says BSE but supplies no code. Verify candidate 531935 only against BSE primary records.
- Obtain issuer/RTA/NSDL/CDSL evidence explicitly crosswalking CSE 11139, BSE security and ISIN INE403501013; establish current RTA/investor-service route.
- No inference about ownership, extinguishment, payment or entitlement.
- Next CSE notice entry: serial 10, ASHA AGRO INDUSTRIES LTD, scrip 11107.

### Milestone status
- Expanded usable release target 20–23 Dec 2026: not end-to-end accepted; searchable evidence, Old Shares Problem Solver, all five feature journeys and mobile/privacy tests remain to be acceptance-tested. No percentage assigned.
- Substantial verified release target 10–24 Jan 2027: historical issuer/security reconciliation, corporate-action rules, browser-local OCR/privacy, mobile QA and deployment verification remain incomplete. No percentage assigned.
- For the three research registers, expected data rows after this unit are 79 / 13 / 24 with 16 / 27 / 14 columns. These are register-entry counts, not fully verified issuer histories.
- Latest data commits: 7d71bea13f52efc676e254ca8252836318c577f0 (issuer register); 800b3e1cd4d0878d6500832bb5d7f37aedd174de (listing evidence, subsequently corrected by c942fa01604b51a713953f8e687d0ff0e6b91457); b297bf30d5c0e5ff5edbb093f7399e1748d85bae (security history). Workflow run lookup for the security commit returned site checks queued and GitLab mirror pending; combined status list was empty. No success/deployment/sync claim.
- Sources: https://www.cse-india.com/listi/company/160 ; https://www.cse-india.com/listi/database/170 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.cse-india.com/upload/download/List%20of%20Z%20Category%20Companies%20to%20be%20delisted%20from%20CSE.html ; https://www.sebi.gov.in/isin/isin_a.html ; https://www.mca.gov.in/Ministry/pdf/llpreg_1994.pdf#page=131

## 13 December 2026 — CSE notice issuer 10: ASHA AGRO INDUSTRIES LTD (scrip 11107)

- Re-inspected the default-branch progress log and the three issuer/security registers before this work unit. The next entry after ASEAN Industrial Structures is serial 10 in CSE Notice CSE/LD/15801/2023 dated 23-Mar-2023: ASHA AGRO INDUSTRIES LTD, scrip 11107.
- Official CSE listed-company profile page 160 identifies scrip 11107, exact name ASHA AGRO INDUSTRIES LTD, initial listing 28-Sep-1993, trading status SUSPENDED, paid-up capital Rs.52,467,000 and Kanpur registered-office address. Official CSE database page 170 identifies scrip 011107, exact name, listing date 1993-09-28 and company status De-listed. Preserve the status difference; neither label proves legal dissolution or holder entitlement.
- The same CSE 217-company notice lists ASHA AGRO INDUSTRIES LTD / 11107 at serial 10 as being delisted from CSE under Rule 21(2)(b).
- SEBI's official alphabetical ISIN directory separately lists ASHA AGRO INDUSTRIES LTD., fully-paid company equity ISIN INE009401014, status Active. This is an exact-name directory observation only; no primary source yet links that ISIN to CSE scrip 11107 or a particular old physical certificate class.
- A secondary company directory reports candidate CIN U01403UP1987PTC008694, class Private, and status Under Liquidation, with a same-name/same-address record. This conflicts with treating the historic CSE issuer as a public listed legal entity without further evidence. No CIN has been entered as verified. A secondary market-data page suggests BSE code 526309 but is not accepted as primary exchange evidence.
- Files changed: issuer-verification-register.csv (VFS-0080); historical-listing-evidence.csv (HLE-0014); issuer-security-history.csv (SEC-0025); progress-log.md.
- Live post-update register counts after re-fetch: issuer verification 80 rows / 16 columns; historical listing evidence 14 rows / 27 columns; security history 25 rows / 14 columns. CSV parser checks show zero malformed-width rows and zero duplicate first-column IDs in all three files. HLE-0014 initially had one extra field; this was detected, corrected in commit f9d916efcb49f883ff1925c54afce81e3c8c4937, re-fetched and revalidated at 27 fields.
- This is one additional issuer evidence record, not a fully verified issuer history. No CIN/legal-entity conversion, BSE admission, security/ISIN crosswalk, current legal status, RTA or investor route is confirmed.
- Annual-report and IEPF queues were not re-audited in this unit. Prior baseline only: 350 annual-report periods (10 reviewed; 340 not reviewed, including 5 access-restricted); 140 IEPF issuer/form rows (70 IEPF-2 and 70 IEPF-4; no issuer-specific original filing evidence captured in that queue). These are not refreshed counts.
- Workflow follow-up for preceding progress-log commit 828a880816e7943846727ac32725fe164f4e82f0: GitHub Actions VARTA site checks run 1134 completed successfully, including HTML/local-link validation and mobile/tablet browser tests; GitHub-to-GitLab mirror run 1260 completed successfully, including all branches and tags. These results apply to that commit. New Asha Agro commits have not yet had their own workflow results checked; do not infer deployment or mirror sync for them.
- Release targets unchanged: expanded usable release 20–23-Dec-2026 remains not end-to-end accepted; substantial verified release 10–24-Jan-2027 remains incomplete. Feature-level acceptance percentages are not assigned without a fresh test audit.
- Next verification: obtain MCA-certified master data and complete CIN/name/class history for candidate U01403UP1987PTC008694; establish whether the private-company record is a conversion of the historic CSE issuer or a distinct entity; retrieve original BSE admission/security master for candidate code 526309; obtain explicit NSDL/CDSL/RTA mapping between CSE 11107 and INE009401014; establish current legal status and investor-service route. Next CSE notice entry: serial 11, ASHOK FASHIONS LTD, scrip 11044.
- Primary sources: https://www.cse-india.com/listi/company/160 ; https://www.cse-india.com/listi/database/170 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.sebi.gov.in/isin/isin_a.html
- Secondary leads, not verified: https://www.zaubacorp.com/ASHA-AGRO-INDUSTRIES-LIMITED-U01403UP1987PTC008694 ; https://www.moneycontrol.com/company-facts/asha/listing/AAI03

## 2026-12-13 — CSE notice serial 11: ASHOK FASHIONS LTD

### Repository inspection and work completed
- Inspected the current canonical GitHub branch before editing. Baseline immediately before this unit: issuer verification 80 data rows, historical listing evidence 14 data rows, security history 25 data rows, and the CSE Rule 21(2)(b) cohort 217 data rows.
- Researched CSE notice serial 11 / scrip 11044, ASHOK FASHIONS LTD. Official CSE profile page 160 reports initial listing 1992-12-19 and trading status SUSPENDED; official CSE database page 170 reports listing 1992-12-17 and status De-listed. The CSE 23-Mar-2023 notice includes the exact issuer and scrip under Rule 21(2)(b).
- Official MCA 1989 incorporation register page 96 records the exact legal name ASHOK FASHIONS LTD, CIN L18101WB1989PLC046587 and incorporation date 30-Mar-1989. This is primary support for the legal incorporation identity; it is not a current master-data extract or proof of present legal status.
- Secondary company directories report dissolved/liquidated status and an alleged prior CIN L99999WB1989PLC046587. These were not accepted as verified because no primary CIN-change filing, final strike-off/liquidation order or current MCA master data was obtained. Secondary market-data pages are inconsistent about whether a BSE code exists; no BSE code or ISIN was added.

### Files changed
- `data/forgotten-shareholders/issuer-verification-register.csv` — added VFS-0081.
- `data/forgotten-shareholders/historical-listing-evidence.csv` — added HLE-0015.
- `data/forgotten-shareholders/issuer-security-history.csv` — added SEC-0026.

### Evidence and limitations
- Primary sources: https://www.cse-india.com/listi/company/160 ; https://www.cse-india.com/listi/database/170 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.mca.gov.in/Ministry/pdf/llpreg_1989.pdf#page=96
- The CSE profile/database listing dates differ by two days (19-Dec-1992 versus 17-Dec-1992); status labels also differ (Suspended versus De-listed). Preserve both observations.
- CSE Rule 21(2)(b) notice inclusion is not evidence of the effective delisting date, dissolution, extinguishment, payment, or holder entitlement. MCA incorporation evidence does not establish current legal status. Security class details, face value, successor, later exchange code, ISIN, RTA and investor route remain unresolved.
- No personal investor data or restricted investor-wise records were accessed.

### Validation and commit record
- Changes committed separately: issuer register `fe69485ad67231d083183ee6ec34b345d16a1a2b`; historical listing evidence `0fdceb8c71f9610b174a19dd62eacfae4d96ebc9`; security history `e6b39cd51efd6c06ecf4fea55bcaa91cd71efa98`.
- Post-write re-fetch, exact CSV field-width validation, duplicate-key validation and Actions/mirror checks are pending in this run; do not treat commits as validated or deployed until those checks return.

### Current data coverage and release gates
- Pre-validation repository counts: issuer verification 80, historical listing evidence 14, security history 25, CSE notice cohort 217. After these three appended records, expected counts are 81, 15, 26 and 217 respectively; refresh after re-fetch before treating as final.
- These are data-entry coverage counts, not fully verified issuer-history counts. The issuer-level history acceptance gate remains legal identity + historical security link/class + material corporate events + current legal status + investor route, with explicit unresolved labels permitted only when the missing evidence is documented. No issuer should be marked fully verified on the basis of this unit alone.
- Expanded usable release target (20–23-Dec-2026): not yet end-to-end accepted; requires tested public issuer search, evidence display, calculation/claim guidance, local-only OCR/privacy checks and deployment verification.
- Substantial verified release target (10–24-Jan-2027): incomplete; requires substantially reconciled issuer/security histories, corporate-action evidence, five feature acceptance tests, mobile/privacy review and verified deployment.

### Next highest-value task
- CSE notice serial 12: ASIA PACIFIC FINANCIAL SERVICES LTD, scrip 11050. First obtain its exact CSE profile/database records, then MCA legal-identity evidence and any primary SEBI/BSE/NSE/depository/RTA/court records. Do not infer links from similar names or directory-only BSE/ISIN hints.

### Post-commit verification — 2026-12-13 (serial 11)
- Re-fetched all three edited CSVs from GitHub after the field-alignment correction. Final live counts: issuer verification 81 rows / 16 columns (SHA `ac2cb026ab055dfa15212705ee97989f8cac7528`); historical listing evidence 15 rows / 27 columns (SHA `4e3fdc5084cc78f412bed3f7f3caf5154a9af7f7e0`); security history 26 rows / 14 columns (SHA `ece209dd062e96442cc6eb410a7b8f1bad0dd638`). CSE notice cohort remains 217 data rows.
- Validation result: zero malformed-width rows and zero duplicate first-column IDs in all three edited CSVs. The first HLE-0015 write had one missing field; this was caught by the validator and corrected in commit `b5ee514f1793703b28122ceba385c040a4b31216`, then re-fetched and validated at 27 columns. No claim of validation is based on the initial write.
- Final progress log blob before this verification note: `8b0d4dafa556cdde1bade3f77bc396e908df8592`. Earlier content commits: `fe69485ad67231d083183ee6ec34b345d16a1a2b`, `0fdceb8c71f9610b174a19dd62eacfae4d96ebc9`, `e6b39cd51efd6c06ecf4fea55bcaa91cd71efa98`; HLE correction: `b5ee514f1793703b28122ceba385c040a4b31216`.
- GitHub Actions lookup for the progress-log commit `67eccfde9ac321930ed1fb1a6821a674764acb1a` returned no workflow runs for the push event. No successful Pages deployment or mirror synchronization is asserted for these commits. Authenticated GitLab mirror controls are not exposed in this run; public search did not identify a verified VARTA mirror endpoint.
- No end-to-end browser test, deployed-page verification, annual-report queue refresh, or IEPF filing queue refresh was completed in this unit. The previous queue counts remain stale and must not be presented as current.


## Scheduled research run — 2026-12-13 — CSE notice serial 13: ATMA STEELS LTD

### Repository inspection and next task
- Re-inspected the live issuer verification, historical listing evidence, security history and progress log before editing. The preceding progress log still identified ASIA PACIFIC FINANCIAL SERVICES LTD (serial 12) as the next task; its VFS-0082 and HLE-0016 entries exist, but the DSE/security-history/progress-log completion mentioned in the previous run was not yet reflected in the live progress log. This run prioritized the next profile-backed CSE notice entry, serial 13, while retaining serial 12's remaining reconciliation as open.
- Refreshed pre-change live counts: issuer verification 82 rows; historical listing evidence 16 rows; security history 26 rows; CSE notice cohort 217 companies.

### Research findings — ATMA STEELS LTD, CSE scrip 11034
- Official CSE company database page 170 records exact issuer name ATMA STEELS LTD, scrip 011034, listing date 1990-11-29, paid-up capital Rs.36,787,500 and status De-listed: https://www.cse-india.com/listi/database/170
- Official CSE notice CSE/LD/15801/2023 dated 23-Mar-2023 includes ATMA STEELS LTD, scrip 11034, at serial 13 under SCRR Rule 21(2)(b): https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1
- Official Delhi Stock Exchange directory, “List of Listed Companies with Delhi Stock Exchange as on 4-Jan-2013”, separately records ATMA STEELS LTD with file no. 6005 (page 6): https://www.dseindia.org.in/list_of_companies.pdf#page=6. Its column is File No.; it is not treated as a proven trading scrip or security identifier and does not establish security continuity.
- No primary current MCA master/name-history record, CSE original admission/security-class document, operative delisting implementation record, BSE security master, ISIN crosswalk, RTA or current investor route was obtained.
- Secondary identity sources conflict. Tofler reports L74110UP1970PLC003353; a 2021 AGM notice for ATMA STEELS LIMITED reproduced in a filing hosted by B.J. Duplex Boards gives C27106UP1990PLC033353; other secondary directories report U74110UP1970PLC003353. These are not reconciled or joined to CSE 11034. A secondary BSE code lead 513313 conflicts with Moneycontrol's own text saying the company is not listed on BSE; no BSE code or ISIN has been accepted.
- CSE “De-listed” status and 2023 notice inclusion are not proof of legal dissolution, extinguishment, payment or individual entitlement. No holder-level or restricted investor data was accessed.

### Files changed and commits
- `data/forgotten-shareholders/issuer-verification-register.csv`: added VFS-0083 — commit `831994b71cdd082eae6b0d3ac7f9cb5cf4956975`.
- `data/forgotten-shareholders/historical-listing-evidence.csv`: added HLE-0017 — commit `344500d879cf456e0d6e3beccc16b9eba49dcf01`.
- `data/forgotten-shareholders/issuer-security-history.csv`: added SEC-0027 — commit `bba612fd25f64944b30be8c3332cd89c564184b7`.

### Post-commit validation
- Re-fetched all three edited files from GitHub.
- Final live counts: issuer verification 83 rows / 16 columns, blob SHA `8d02ef4057227da7236f1f2738b47bae41a5442a`; historical listing evidence 17 rows / 27 columns, blob SHA `e0857090ce5fcb8d387a0ae6ca5dc556cd6d1846`; security history 27 rows / 14 columns, blob SHA `6dce609fcc685de54a93434bda415efd8c376f6a`.
- All three files: zero malformed-width rows and zero duplicate first-column IDs. New records VFS-0083, HLE-0017 and SEC-0027 present after re-fetch. No automatic full legal/security crosswalk can be asserted from these checks.

### Outstanding work and release gates
- Serial 12 ASIA PACIFIC FINANCIAL SERVICES LTD remains incomplete: add DSE 7452 evidence to the historical ledger if its source metadata is fully normalized, add the separate SEBI ISIN observation without implying continuity, and update security history/progress log; obtain MCA certified CIN/name history and explicit CSE/DSE/ISIN crosswalk.
- Serial 13 ATMA STEELS LTD remains provisional: resolve CIN/class/legal-status conflicts through primary MCA/court evidence; obtain original security class/face value, effective delisting evidence, any later exchange/ISIN mapping, RTA and investor route.
- Expanded usable release target (20–23-Dec-2026): not accepted end-to-end. Required gates remain public issuer search/evidence display, user-facing problem solver, calculator and free claim guidance, browser-local OCR privacy/redaction tests, mobile checks and verified deployment.
- Substantial verified release target (10–24-Jan-2027): incomplete. Required gates remain issuer/security/legal event reconciliation, material corporate-action evidence, acceptance tests for all five features, privacy/mobile review and deployed-site verification.
- Data-entry counts are not fully verified issuer histories. No verified-history percentage is claimed in this run. GitHub Actions/Pages and GitLab mirror status were not checked in this unit; deployment and mirror sync are unverified. Authenticated GitLab controls and external Claude/DeepSeek/Gemini/Grok/Meta AI/Bolt/Copilot invocation are not available through this run; no such tools are claimed as used.

### Next highest-value task
- Complete the interrupted serial 12 ASIA PACIFIC FINANCIAL SERVICES LTD cross-exchange evidence normalization and preserve the unlinked SEBI ISIN as a separate observation; then proceed to serial 14 AURANGABAD PAPER MILLS LTD, scrip 11115.

## 2026-12-13 — completion of serial 12 cross-exchange evidence normalization

- Re-inspected the live main-branch issuer, historical-listing, security-history registers and progress log before editing. Pre-change counts: issuer verification 83 rows, historical listing evidence 17 rows, security history 27 rows; CSE notice cohort 217 rows.
- Completed the interrupted evidence normalization for ASIA PACIFIC FINANCIAL SERVICES LTD, CSE notice serial 12 / CSE scrip 11050.
- Confirmed the official DSE PDF title and as-of date: “List of Listed Companies with Delhi Stock Exchange as on 4-Jan-2013”. Page 5, entry 224, records exact name ASIA PACIFIC FINANCIAL SERVICES LTD and File No. 7452. The document's field is explicitly “File No.”; this is not relabelled as a trading scrip or proven security identifier.
- SEBI's official ISIN alphabetical directory separately records ASIA PACIFIC FINANCIAL SERVICES LIMITED, company equity fully paid-up, ISIN INE011101016, status ACTIVE. This remains a distinct identifier observation; no CSE/DSE-to-ISIN continuity is inferred.
- Added HLE-0018 to the historical listing evidence ledger for the DSE directory observation and SEC-0028 to the security-history ledger for the SEBI ISIN observation. Existing VFS-0082 already records CSE profile scrip 11050, CSE notice inclusion, DSE file no. 7452 and the separate SEBI ISIN lead.
- Primary sources: CSE profile https://www.cse-india.com/listi/company/160 ; CSE notice https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; DSE directory https://www.dseindia.org.in/list_of_companies.pdf#page=5 (page 5, entry 224); SEBI ISIN directory https://www.sebi.gov.in/isin/isin_a.html .
- Remaining serial 12 gaps: no primary MCA master/name/CIN history; CSE profile leaves CIN and initial listing date blank; no original DSE admission/security-class record; no depository/RTA crosswalk linking CSE 11050, DSE file no. 7452 and INE011101016; no verified current investor-service route. Secondary CIN and BSE code leads remain excluded from verified identifiers.
- CSE suspended status, DSE 2013 directory inclusion and SEBI ISIN Active status are separate source observations. None proves the same security, current legal status, dissolution, payment, extinguishment or individual entitlement.
- No restricted investor-wise records or personal shareholder data accessed.
- Pre-change counts: 83 / 17 / 27; expected after this unit: issuer verification 83, historical listing evidence 18, security history 28; CSE cohort 217. Post-write re-fetch and CSV validation must confirm these counts before treating the commit as complete.
- Release gates remain open: expanded usable release target 20–23-Dec-2026 is not end-to-end accepted; substantial verified release target 10–24-Jan-2027 is incomplete. No verified-history percentage is claimed. Annual-report and IEPF workqueues were not refreshed in this unit; their earlier counts are stale.
- Next highest-value task: CSE notice serial 14, AURANGABAD PAPER MILLS LTD, scrip 11115; first reconcile its exact CSE and other regional-exchange records, then seek primary MCA/CIN and security continuity evidence.

### Post-commit re-fetch and validation — serial 12

- Re-fetched all three issuer/security CSVs from GitHub after the HLE-0018 correction.
- Final live counts: issuer verification 83 rows / 16 columns (blob SHA `8d02ef4057227da7236f1f2738b47bae41a5442a`); historical listing evidence 18 rows / 27 columns (blob SHA `5dd234d4695a550b1c6ad439114a0478fa171b5e`); security history 28 rows / 14 columns (blob SHA `2004798b1bec2f8c3a7cec88cbabe979ff00335c`).
- All three files: zero malformed-width rows and zero duplicate first-column IDs. HLE-0018 initially had one missing verification-status field; the validator caught it, the row was realigned to the 27-column header in commit `a58979f804adcc0859f8aa27ff418287785f9408`, and the corrected file was re-fetched and passed validation.
- Data commits: HLE-0018 `0e969b1d23fc4602912c731e301f1f1d82fb9600`; SEC-0028 `fac095569a1707e5d85417297e2e23f6d485826e`; progress log `13f385f3d67f4fa292445573f84df498e52ccf51`; HLE field-alignment correction `a58979f804adcc0859f8aa27ff418287785f9408`.
- GitHub Actions lookup for progress commit `13f385f3d67f4fa292445573f84df498e52ccf51` returned no push workflow runs. Pages deployment and GitLab mirror synchronization remain unverified. No site test or mirror success is claimed.
- The issuer register and CSE cohort were unchanged; the cohort remains 217 notice entries. Counts are data-entry coverage, not fully verified issuer histories.

## 2026-12-13 — CSE notice serial 14: AURANGABAD PAPER MILLS LTD

- Researched CSE notice serial 14 / scrip 11115. Official CSE database page 180 records exact name AURANGABAD PAPER MILLS LTD, scrip 011115, paid-up capital Rs.58,141,380, listing date 1991-03-23 and status De-listed. The 23-Mar-2023 CSE notice includes scrip 11115 at serial 14 under SCRR Rule 21(2)(b).
- Official DSE directory “List of Listed Companies with Delhi Stock Exchange as on 4-Jan-2013” separately records exact name AURANGABAD PAPER MILLS LTD, File No. 6090, page 6 / entry 252. The source column is File No.; this is not asserted to be a trading scrip or proof of security continuity.
- MCA-hosted company-name list records CIN L21000MH1974PLC017962 for AURANGABAD PAPER MILLS LIMITED. This supports a legal-name/CIN record but is not a current MCA master-data extract or current legal-status determination.
- SEBI's ISIN allocation annexure records Aurangabad Paper Mills Ltd, ISIN INE525C01014, circular date 26-Dec-2001; SEBI's current alphabetical directory separately lists exact name AURANGABAD PAPER MILLS LIMITED as fully-paid company equity with the same ISIN and status Active. This is not a proven crosswalk to CSE 11115 or DSE File No. 6090.
- Added VFS-0084, HLE-0019 (CSE listing evidence), HLE-0020 (DSE directory evidence) and SEC-0029 (SEBI ISIN observation). Source URLs and page/entry details are in the CSV records.
- Primary sources: https://www.cse-india.com/listi/database/180 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.dseindia.org.in/list_of_companies.pdf#page=6 ; https://www.mca.gov.in/LLP/dca/EES_Companies_List/CompanyListA_F.pdf#page=173 ; https://www.sebi.gov.in/sebi_data/commondocs/AnnexureA20052014_p.pdf#page=51 ; https://www.sebi.gov.in/isin/isin_a.html .
- Remaining: current MCA master/status and any name/CIN history; original CSE/DSE security class and face value; operative delisting implementation; NSDL/CDSL/RTA crosswalk connecting CSE 11115, DSE File No. 6090 and INE525C01014; current RTA/investor route. No personal or restricted investor-wise records accessed; no ownership or entitlement inferred.
- Pre-change counts after serial 12: issuer 83, historical evidence 18, security history 28; CSE cohort 217. Post-change counts expected: 84 / 20 / 29 / 217. These are data-entry counts, not fully verified issuer histories.

### Post-commit validation — serial 14
- Re-fetched the three edited CSVs from GitHub. Final counts: issuer verification 84 rows / 16 columns (blob SHA `3952e203e7a1c200d161353e53fa8493bcafdec6`); historical listing evidence 20 rows / 27 columns (blob SHA `fe0e8308ad7e69b282532f7409a59aadfb57f04b`); security history 29 rows / 14 columns (blob SHA `2236a65ed89ef3ea1c254305b8e9c6d9b9e67536`). Zero malformed-width rows and zero duplicate IDs in all three.
- HLE-0019 and HLE-0020 initially had one extra field each; validation caught this. Both were aligned to the 27-column header in commit `89ac84b4cfe1607dd7361f564ed0b05e806be4ee`, re-fetched and passed validation.
- Data commits: VFS-0084 `bc6fea2d23cb16b389a73ec36f2f5aad81b21c44`; HLE entries `707190ef92a80239587554bce49dd7c6aadb94ab`; SEC-0029 `c471f18619c93dc564211469a91adbdb5a167cb1`; HLE correction `89ac84b4cfe1607dd7361f564ed0b05e806be4ee`.
- Workflow lookup for preceding progress commit `ddea54ccbd1c18a1876b6894e03953249830d465` returned Mirror GitHub repository to GitLab run 1283 in_progress and VARTA site checks run 1157 queued. These are not success results. This unit's own commits and Pages/mirror state require a fresh workflow check after the final progress-log commit.
- Expanded usable release target 20–23-Dec-2026 remains not accepted end-to-end; substantial verified release target 10–24-Jan-2027 remains incomplete. No verified-history percentage is claimed. Next issuer in notice order: serial 15, B C L FINANCIAL SERVICES LTD, scrip 12051.


## Scheduled research run — 2026-12-14 — CSE notice serial 15: B C L FINANCIAL SERVICES LTD

- Re-inspected the live issuer, historical-listing, security-history registers and progress log before editing. Pre-change data rows: issuer verification 84; historical listing evidence 20; security history 29; CSE notice cohort 217.
- Official CSE Company Database page 210 records exact name B C L FINANCIAL SERVICES LTD, scrip 012051, paid-up capital Rs.53,754,000, listing date 1994-12-29 and status De-listed: https://www.cse-india.com/listi/database/210 . The CSE 23-Mar-2023 notice includes scrip 12051 at serial 15 under Rule 21(2)(b): https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 .
- RBI's official cancelled-CoR list, document dated 09-May-2025 and titled “List of NBFCs and ARCs whose CoR has been cancelled by the RBI”, records B C L Financial Services Ltd at entry 525, Kolkata Regional Office, address 1/1 Camac Street, Calcutta 700016. The list is stated as CoRs cancelled as at 31-Dec-2024: https://www.rbi.org.in/hindi1/Upload/content/PDFs/NBFCsandARCsCancelled26032024.PDF#page=15 . This is a regulatory registration event, not evidence of company dissolution or share extinguishment.
- Added VFS-0085, HLE-0021 and SEC-0030. No CIN, ISIN, later BSE/NSE code, security class/face value, effective CSE delisting implementation, RTA or investor route was established. No holder-level data accessed and no entitlement inferred.
- Expected post-change data rows: issuer 85, historical evidence 21, security history 30; CSE notice cohort 217. These counts represent ledger coverage only, not fully verified issuer histories.
- Release gates: expanded usable release target 20–23-Dec-2026 remains unaccepted; five feature acceptance tests, browser-local OCR/privacy review, mobile tests and deployment verification remain open. Substantial verified release target 10–24-Jan-2027 remains incomplete. No verified-history percentage claimed.
- Next highest-value candidate in notice order: serial 16, B C L TRANSPORT FINANCE LTD (scrip 29460), while serial 15 legal identity/security continuity remains unresolved.

## 2026-12-14 — CSE notice serial 16: B C L TRANSPORT FINANCE LTD

- Inspected the live issuer, historical-listing and security-history registers and this progress log before editing. Pre-change data rows: issuer 85, historical evidence 21, security history 30; CSE notice cohort remains 217.
- Official CSE company database page 220 records B C L TRANSPORT FINANCE LTD, scrip 029460, listing date 1997-02-26, paid-up capital Rs.20,00,000 and status Suspended. The official CSE notice CSE/LD/15801/2023 dated 23-Mar-2023 includes scrip 29460 at serial 16 under Rule 21(2)(b).
- Official MCA Kolkata defaulting-company list PDF page 22, entry 1515, records BCL TRANSPORT FINANCE LIMITED and registration number 32553. This is an official historical registration-number observation, not a CIN or current-status extract. Secondary directories suggest CIN U67120WB1980PLC032553 and former CIN L67120WB1980PLC032553; neither was promoted to verified.
- Added VFS-0086, HLE-0022 and SEC-0031. SEC-0031 explicitly labels 32553 as an MCA registration number, not a CIN. No security continuity, ISIN, BSE/NSE listing, RTA, current legal status or entitlement is inferred.
- Sources: https://www.cse-india.com/listi/database/220 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.mca.gov.in/Ministry/Defaultingcomp/KOLKATA.pdf#page=22 . Retrieved/reviewed 2026-12-14.
- Commits: issuer register 6a0a6beac6a9f7c8ff2923174ce062fe193f4a72; historical evidence 3c25765c42fe823db554f2a89cc47e424807bc6c; security history 796bfbcd064dd3ff400354f6ba8533696d857abc. Progress-log commit follows separately.
- Validation required after this entry: re-fetch all four files from GitHub; check row widths against headers, duplicate IDs and exact VFS references. Current target counts after the three CSV additions: issuer 86, historical evidence 22, security history 31; notice cohort 217.
- Remaining: obtain current MCA master/CIN history for registration number 32553; CSE original security-class/admission and operative delisting implementation; depository/ISIN/RTA crosswalk; material corporate events and current investor route. CSE Suspended status is not legal dissolution or share extinguishment.
- Release gates: expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature acceptance tests, privacy-first browser-local OCR, mobile tests, evidence display and deployment verification. Substantial verified release target 10–24-Jan-2027 remains incomplete. Register rows are data-entry coverage, not completed issuer histories; no completion percentage is asserted.
- Next notice-order candidate: serial 17, B D KHAITAN & CO LTD, scrip 12120; first resolve serial 16 legal identity/security continuity as primary sources become available.
- Post-write QA caught HLE-0022 initially had 26 fields against the 27-column schema; inserted the missing blank later-ISIN field and committed the correction as 7be75de2ca0810fd094c3901445c5cd472f6c5cf. Re-fetched all three CSVs: issuer 86 rows/16 columns, historical evidence 22/27, security history 31/14; zero malformed rows and zero duplicate IDs. Latest verified blob SHAs: issuer e300b93a17f80a3e8b8b051f2d65aaf55cacfcad; historical evidence 5aa308beebb89af2263c934bcb5884e6f984c520; security history b549cc8c074bf834250602883914f029e22caaea.
- GitHub Actions lookup for progress commit cd95d65239200bd796b07d9dd8fd2a7bb4e0643d returned VARTA site checks run 1170 and GitHub-to-GitLab mirror run 1296, both in_progress at check time. No success/deployment/mirror-sync claim until terminal results are fetched.


## Scheduled research run — 2026-12-14 — correction of CSE notice sequence and serial 16: B T W INDUSTRIES LTD

- Re-inspected the live progress log and all three issuer/security CSVs before editing. Pre-change rows: issuer verification 86, historical listing evidence 22, security history 31; CSE notice cohort 217.
- A source-image check of page 1 of the original CSE notice CSE/LD/15801/2023 (23-Mar-2023) revealed an important sequencing error in the prior progress note: serial 16 is B T W INDUSTRIES LTD, scrip 12031; serial 17 is BAGRI MINERALS AND CHEMICALS LTD, scrip 12056. B C L TRANSPORT FINANCE LTD (scrip 29460) is present in the CSE company database but is not serial 16 in the 217-company notice. Its existing VFS-0086 record is retained as a separate CSE issuer lead, not counted as a notice-cohort entry. The earlier statement identifying it as notice serial 16 is superseded by this correction.
- The notice page 1 explicitly states that the listed 217 companies are being delisted under Rule 21(2)(b) of the Securities Contracts (Regulation) Rules, 1957; its table row 16 names B T W INDUSTRIES LTD / 12031. Source: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1
- CSE Company Database page 220 reports B T W INDUSTRIES LTD, scrip 012031, listing date 1992-09-04, paid-up capital Rs.342,750,000 and status De-listed. CSE listed-company profile page 220 separately reports initial listing 06-Sep-1992 and trading status SUSPENDED. Both dates/status observations are preserved; no operative individual delisting date is inferred. Sources: https://www.cse-india.com/listi/database/220 ; https://www.cse-india.com/listi/company/220
- Added VFS-0087, HLE-0023 and SEC-0032. No CIN, legal name history, security class/face value, later exchange/ISIN, current legal status, corporate events, RTA or investor route was established. No personal/restricted investor-wise data accessed and no holder entitlement inferred.
- Commits: issuer register 1728eb7f2ad27219b0c5f657dcef93803e06fb49; historical evidence c465cf80b246b409390baddc492a2d5221e0b2bd; security history 01fad1304f1891c09514bfbfdf63a69097e803d6. This progress-log correction is committed separately.
- Post-commit validation required: re-fetch all four edited files, validate exact CSV field counts/unique IDs, confirm VFS-0087 references and row counts. Expected counts: issuer 87 / 16 columns; historical evidence 23 / 27; security history 32 / 14; CSE notice cohort 217.
- Release gates unchanged: expanded usable release target 20–23-Dec-2026 not accepted; five feature acceptance tests, privacy-first browser-local OCR, mobile usability, evidence display and deployment verification remain open. Substantial verified release target 10–24-Jan-2027 incomplete. Data-entry coverage is not fully verified issuer-history coverage; no completion percentage claimed.
- Next notice-order issuer: serial 17, BAGRI MINERALS AND CHEMICALS LTD, scrip 12056. Also reconcile VFS-0086 as a separate CSE lead without assigning it a CSE notice serial.

## Scheduled research run — 2026-12-14 — CSE notice serial 17: BAGRI MINERALS And CHEMICALS LTD

- Re-inspected the live issuer, historical-listing and security-history registers and progress log before editing. Pre-change rows: issuer 87, historical evidence 23, security history 32; CSE notice cohort 217.
- Official CSE Company Database page 210 records BAGRI MINERALS And CHEMICALS LTD, scrip 012056, paid-up capital Rs.72,001,000, listing date 1995-03-30 and status De-listed. CSE notice CSE/LD/15801/2023 dated 23-Mar-2023 includes exact scrip 12056 at serial 17 under SCRR Rule 21(2)(b).
- CSE's archived Z-category delisting list separately records Bagri Minerals & Chemicals Ltd at 56 II Bhoiwada, Mumbai 400002. SEBI order WTM/RKA/EFD/38/2016 dated 18-Mar-2016 identifies Bagri Minerals and Chemicals Limited at the same registered-office address and expressly states its shares were listed on Ahmedabad Stock Exchange. The SEBI order records investor complaints unresolved since 2002 and restrains market access and securities dealing until SCORES authentication and grievance resolution. This is a historical conditional regulatory direction; current compliance/restraint status has not been established. The Ahmedabad listing is a separate exchange observation; no Ahmedabad scrip or cross-exchange security equivalence inferred.
- Secondary directories suggest CIN U14210MH1979PLC041238 and a prior U14210MH1986PLC041238, but conflict on which is current/previous. Neither is promoted to verified without an MCA certified master/name-history extract. No ISIN, later BSE/NSE security, RTA, depository crosswalk or current investor route established.
- Added VFS-0088, HLE-0024 (CSE), HLE-0025 (SEBI/Ahmedabad listing observation), SEC-0033 (CSE scrip) and SEC-0034 (SEBI order observation). No investor-wise data accessed and no ownership/entitlement inferred.
- Primary sources: https://www.cse-india.com/listi/database/210 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.cse-india.com/upload/download/List%20of%20Z%20Category%20Companies%20to%20be%20delisted%20from%20CSE.html ; https://www.sebi.gov.in/sebi_data/attachdocs/1458307507867.pdf . Secondary CIN leads: https://www.zaubacorp.com/BAGRI-MINERALS-AND-CHEMICALS-LIMITED-U14210MH1979PLC041238 ; https://www.tofler.in/bagri-minerals-and-chemicals-limited/company/U14210MH1986PLC041238 . Reviewed 2026-12-14.
- Data commits: VFS-0088 0999016b6d91192fa8b17f7a187725b2dd6c9ccd; HLE-0024/HLE-0025 f0d3418ecc543cb11b4431cd7c56101487c5db90; SEC-0033/SEC-0034 85fa84d2589b663ee6c94500bab1da5fa30cb6e4. Post-write validation and progress-log commit follow below.
- Remaining: obtain MCA certified CIN/name history and current status; Ahmedabad and CSE original admission/security class and operative exit records; later SEBI compliance order; issuer corporate-event chain, ISIN, RTA/depository and current investor route. SEBI's 2016 order and CSE delisting do not establish dissolution, extinguishment, payment or holder entitlement.
- Release gates: expanded usable release target 20–23-Dec-2026 remains unaccepted pending feature journeys/acceptance tests, browser-local OCR privacy checks, mobile tests, evidence display and deployment verification. Substantial verified release target 10–24-Jan-2027 remains incomplete. Register row counts represent data-entry coverage, not fully verified issuer histories; no verified-history percentage asserted.
- Next notice-order target: serial 18, BALAJI STEEL TUBES And PIPES LTD, scrip 12089. Serial 17 legal identity/security continuity remains open pending MCA/exchange primary records.
- Post-commit validation: re-fetched issuer-verification-register.csv (88 data rows, 16 columns; 0 malformed-width rows; 0 duplicate IDs), historical-listing-evidence.csv (25 rows, 27 columns; 0 malformed-width rows; 0 duplicate IDs) and issuer-security-history.csv (34 rows, 14 columns; 0 malformed-width rows; 0 duplicate IDs). Confirmed HLE-0024/HLE-0025 and SEC-0033/SEC-0034 reference existing VFS-0088. Final re-fetch blob SHAs: issuer 70a4bffe2573a3b136208990449b4f404690409e; historical 6c626ebbbdab092f6cf4cc7043b9993a17afdeae; security 17d6e3629b5cbef94563db4a9f2f8488a98b332d.
- Progress log itself re-fetched after commit; blob SHA 2e6af52a16a2a62bc63af41775be28702ecc128d. Actions for progress commit bfb0c86f1108356ad32bde63e3ad5f7e90a176fb: site checks run 1180 queued; GitHub-to-GitLab mirror run 1306 in_progress. No successful test, deployment or mirror-sync claim.


## Automation research update — 2026-12-14 (CSE notice serial 18; correction of serial attribution)
- Re-inspected all three live registers and this progress log before editing. Starting counts: issuer 88, historical evidence 25, security history 34; CSE notice cohort 217.
- Corrected VFS-0086 and HLE-0022: B C L TRANSPORT FINANCE LTD (CSE 29460) is not in the 23-Mar-2023 notice. The notice itself places B T W INDUSTRIES LTD, scrip 12031 at serial 16, BAGRI MINERALS AND CHEMICALS LTD, scrip 12056 at serial 17, and BALAJI STEEL TUBES AND PIPES LTD, scrip 12089 at serial 18. This correction is based on the primary CSE notice.
- Added VFS-0089, HLE-0026 and SEC-0035 for BALAJI STEEL TUBES AND PIPES LIMITED. CSE database page 250 records scrip 012089, listing 1994-11-17, paid-up capital Rs.64,083,100 and De-listed status. The 23-Mar-2023 CSE notice confirms serial 18. MCA-hosted ROC Kanpur list dated 30-Aug-2018, page 33/entry 2132, records exact company name and CIN U01403UP1992PLC014751.
- Secondary sources report former name BALAJI INDUSTRIES LIMITED and strike-off status, but no current MCA master/certified name history or strike-off/restoration order was retrieved. These remain unverified leads. The CIN NIC classification does not itself establish the historical business/name sequence; investigate rather than infer.
- Sources: https://www.cse-india.com/listi/database/250 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.mca.gov.in/Ministry/pdf/ROCKanpurFinal_30082018.pdf#page=33 . Secondary lead: https://www.zaubacorp.com/BALAJI-STEEL-TUBES-AND-PIPES-LIMITED-U01403UP1992PLC014751 . Reviewed 2026-12-14.
- Remaining for this issuer: current MCA legal status and any restoration order; certified CIN/name history; original CSE admission/security class and effective delisting; ISIN and BSE/NSE/depository/RTA crosswalk; material corporate events and current investor route. No entitlement inference.
- CSV row counts after intended update: issuer 89, historical evidence 26, security history 35; notice cohort remains 217. Data coverage is not fully verified issuer histories. No verified-history completion percentage asserted.
- Release gates unchanged: expanded usable release target 20–23-Dec-2026 requires five feature acceptance journeys, privacy-first browser-local OCR tests, mobile/evidence-display tests and verified deployment; substantial release target 10–24-Jan-2027 requires primary legal/security lineage, corporate events and investor routes. Both remain incomplete.
- GitHub Actions, deployed Pages and GitLab mirror must be checked against the final progress commit; no status is inferred from earlier runs.

## Automation research update — 2026-12-14 (CSE notice serial 19)
- Re-inspected the live issuer, historical-listing and security-history registers and progress log before editing. Starting data rows: issuer 89, historical evidence 26, security history 35; CSE notice cohort 217.
- Added VFS-0090, HLE-0027 and SEC-0036 for BARAR VANSPATI LTD, CSE scrip 12090. Official CSE database page 240 records listing date 1992-02-17, paid-up capital Rs.34,900,000 and status De-listed. The CSE notice CSE/LD/15801/2023 dated 2023-03-23 lists the exact issuer/scrip at serial 19. CSE's Z-category list separately records scrip 12090 and historical address 51/52, Suanpada, P.S. Ramchandrapur, Anandpur, Keonjhar 758-021.
- No CIN, security class beyond the database's generic equity context, ISIN, later exchange, legal status, corporate event chain, RTA or investor route was established. No secondary candidate was promoted to verified. CSE delisting does not prove dissolution, extinguishment, payment or entitlement.
- Sources: https://www.cse-india.com/listi/database/240 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.cse-india.com/upload/download/List%20of%20Z%20Category%20Companies%20to%20be%20delisted%20from%20CSE.html . Reviewed 2026-12-14.
- Next action: obtain current MCA master/certified CIN and name history; search ROC Odisha, issuer filings, court/NCLT and Gazette; obtain CSE admission/security-class and operative delisting records; establish ISIN/successor/RTA/depository and investor-service route.
- After this unit expected counts: issuer 90, historical evidence 27, security history 36; CSE notice cohort remains 217. These are data-entry counts, not fully verified issuer histories.
- Release acceptance: expanded usable target 20–23-Dec-2026 remains unaccepted pending five feature journeys, browser-local OCR privacy tests, mobile/evidence-display checks and deployment verification. Substantial verified target 10–24-Jan-2027 remains incomplete pending primary legal/security lineage, corporate events and investor routes. No verified-history completion percentage asserted.

## Research update — 2026-12-14 (CSE notice serial 20)
- Re-inspected live registers and progress log before edits. Starting rows: issuer 90, historical evidence 27, security history 36; CSE notice cohort 217.
- Added VFS-0091, HLE-0028 and SEC-0037 for BASERA CEMENTS LTD, CSE scrip 12077. Official CSE database page 250 records listing 1995-05-23, paid-up capital Rs.64,806,000 and De-listed status. CSE notice CSE/LD/15801/2023 dated 2023-03-23 lists exact issuer/scrip at serial 20. MCA 1991 incorporation register entry 3576 records exact name, CIN U26943RJ1991PLC005838 and incorporation 1991-02-21. SEBI ISIN directory separately lists exact-name fully-paid equity INE022901016 as Active; no security crosswalk to CSE scrip is inferred. Secondary directories report Under Liquidation; no primary liquidation order was captured.
- CSE Z-category list also records scrip 12077 and Jaipur address D-61/A-2, Sawai Madho Singh Circle, Bani Park. No primary record yet establishes security class/face value, effective delisting, liquidation order, liquidator, RTA or investor route.
- Sources: https://www.cse-india.com/listi/database/250 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.mca.gov.in/Ministry/pdf/llpreg_1991.pdf#page=68 ; https://www.sebi.gov.in/isin/isin_b.html . Reviewed 2026-12-14.
- After update expected rows: issuer 91, historical evidence 28, security history 37; notice cohort 217. These are research/data-entry counts, not completed issuer histories.
- Next target: serial 21 BEMCO JACKS AND ALLIED PRODUCTS LTD, scrip 12153. Release gates remain unaccepted: five feature journeys, browser-local OCR/privacy, mobile/evidence tests and deployment verification remain open for expanded release; primary legal/security lineage, corporate events and investor routes remain open for substantial release.

 
## Automation research update — 2026-12-14 (CSE notice serial 21: BEMCO JACKS AND ALLIED PRODUCTS LTD)

- Re-inspected the live progress log and the three current research registers before editing. Starting rows: issuer 91, historical evidence 28, security history 37; the original CSE notice remains a 217-company cohort. The previous progress entry's stated next target (serial 21) was checked against the primary notice.
- Official CSE Company Database page 250 records BEMCO JACKS And ALLIED PRODUCTS LTD, scrip 012153, listing date 1986-11-13, paid-up capital Rs.5,000,000 and status De-listed. The CSE notice CSE/LD/15801/2023 dated 23-Mar-2023 includes exact issuer/scrip at serial 21.
- Official MCA Karnataka defaulting-company list page 19, entry 1137, records exact issuer name and registration number 3600. This is explicitly a registration-number observation, not a CIN or current-status record.
- Secondary company directory reports candidate CIN U29222KA1979PLC003600 and current Active status. A secondary regulatory index and institutional annual-report index identify BSE code 522055 and a compulsory-delisting lead dated 11-Oct-2004. These are retained as leads only; no primary BSE admission/delisting order or ISIN crosswalk was retrieved. No linkage between CSE 12153 and BSE 522055 is asserted.
- Added VFS-0092, HLE-0029 and SEC-0038/SEC-0039/SEC-0040. No holder data, certificate images or restricted investor-wise data accessed; no ownership or entitlement inferred.
- Sources: https://www.cse-india.com/listi/database/250 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.mca.gov.in/Ministry/Defaultingcomp/KARNATAKA.pdf#page=19 . Secondary leads: https://watchoutinvestors.com/regu_orders.asp?currentPage=1701&indicted_by=BSE&type=C ; https://library.iima.ac.in/public/resource/Annual_Reports_1997_2021.pdf#page=22 ; https://www.zaubacorp.com/BEMCO-JACKS-AND-ALLIED-PRODUCTS-LIMITED-U29222KA1979PLC003600 . Reviewed 2026-12-14.
- Data commits: issuer 6ff1d8254588c8bc6dd6f14be3a90c6317504c33; historical evidence a831e51fc1e1d7fd8414da3a01d1349dfd4c9995; security observations 6f75581b68e5e1c6a490b6d6d9591372e03452ba, 223c68ed8bb8803d1a6e2f108494bb9810b880b4 and 4161976aaeef2851bd6ec1499f03c9554c1687c9.
- Remaining: obtain MCA current master/certified CIN and name history; retrieve primary BSE 522055 admission/delisting notice and ISIN history; obtain CSE original security-class/admission and operative exit documents; seek NSDL/CDSL/RTA crosswalk and current investor route. The CSE De-listed label and secondary BSE delisting lead do not establish dissolution or extinguishment.
- After data commits expected rows: issuer 92, historical evidence 29, security history 40; notice cohort 217. These are research coverage counts, not completed issuer histories.
- Release gates: expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature acceptance journeys, browser-local OCR/privacy tests, mobile/evidence display and deployment verification. Substantial verified release target 10–24-Jan-2027 remains incomplete pending primary legal/security lineage, corporate events and investor routes. No verified-history completion percentage asserted.
- Next notice-order target: serial 22, BEST BOARDS LTD, scrip 12158.


## Automation research update — 2026-12-14 (CSE notice serial 22: BEST BOARDS LTD)

- Re-inspected live registers and this progress log before edits. Starting rows: issuer 92, historical evidence 29, security history 40; CSE notice cohort 217.
- Official CSE Company Database page 290 records BEST BOARDS LTD, scrip 012158, listing date 1988-02-26, paid-up capital Rs.44,900,000 and status De-listed. CSE notice CSE/LD/15801/2023 dated 23-Mar-2023 includes exact issuer/scrip at serial 22.
- Official Delhi Stock Exchange delisting list page 17 separately records BEST BOARDS LTD., DSE code 5743, date 12-Jul-2004. This is a separate exchange observation; no equivalence or continuous-security link to CSE 12158 is asserted.
- Secondary directory and institutional leads were not promoted into legal identity. No primary CIN, current MCA legal status, ISIN, RTA or depository crosswalk was captured. A DRT case-list mention and company-petition listing are not treated as proof of winding-up outcome.
- Added VFS-0093, HLE-0030 and SEC-0041/SEC-0042. No investor-wise data, holder names, folio/certificate numbers or private documents accessed.
- Sources: https://www.cse-india.com/listi/database/290 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.dseindia.org.in/delisting.pdf#page=17 . Reviewed 2026-12-14.
- Remaining: obtain MCA current master/certified CIN and name history; original CSE and DSE admission/security-class records; effective CSE delisting details; historical ISIN and RTA/NSDL/CDSL crosswalk; current legal status and investor route. CSE/DSE delisting does not establish dissolution, extinguishment, payment or entitlement.
- Expected rows after data commits: issuer 93, historical evidence 30, security history 42; notice cohort 217. Counts are research coverage, not fully verified issuer histories.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature acceptance journeys, browser-local OCR/privacy, mobile/evidence tests and deployment verification. Substantial verified release target 10–24-Jan-2027 remains incomplete pending primary legal/security lineage, corporate events and investor routes.
- Next notice-order target: serial 23, BHARATPUR NUTRITIONAL PRODUCTS LTD, scrip 14025.


## Automation research update — 2026-12-14 (CSE notice serial 23: BHARATPUR NUTRITIONAL PRODUCTS LTD)

- Re-inspected live default-branch progress log and registers before edits. Starting rows: issuer-verification 93, issuer-security-history 42, historical-listing-evidence 30, issuer-identity-evidence 63, IEPF issuer/form queue 140, CSE notice cohort 217.
- Official CSE database page 290 records scrip 014025, listing date 1997-02-26, paid-up capital Rs.15,000,000 and De-listed status. CSE notice CSE/LD/15801/2023 includes exact issuer/scrip at serial 23. Official MCA list of companies registered up to 1980, page 166 entry 5506, records exact legal name, historical CIN L15499RJ1937PLC001636 and incorporation date 21-Apr-1937.
- Secondary current profiles report U15499RJ1937PLC001636 and Active/unlisted status. Current MCA master/certified CIN conversion history not retrieved; L/U prefix and current-status conflict remains unresolved. A 2026 DRT recovery sale proclamation names the company among defendants; this is not a winding-up order and does not prove successor relationship or shareholder entitlement.
- Added VFS-0094, HLE-0031, SEC-0043/SEC-0044 and issuer identity evidence. No restricted investor-wise data or holder personal data accessed.
- Sources: https://www.cse-india.com/listi/database/290 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.mca.gov.in/Ministry/pdf/llpreg_1980.pdf#page=166 . Secondary conflict leads: https://www.zaubacorp.com/BHARATPUR-NUTRITIONAL-PRODUCTS-LIMITED-U15499RJ1937PLC001636 ; https://www.tofler.in/bharatpur-nutritional-products-limited/company/L15499RJ1937PLC001636 . Reviewed 2026-12-14.
- Remaining: current MCA master/certified CIN history; CSE security class/admission and operative exit; ISIN and RTA/depository crosswalk; relevant DRT outcome. CSE De-listed and DRT defendant status do not establish dissolution, extinguishment, payment or entitlement.
- Expected rows after commits: issuer 94, security history 44, historical evidence 31, identity evidence 64; notice cohort 217. IEPF issuer/form queue remains 140 unverified issuer/form checks. These are coverage counts, not completed issuer histories.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature journeys, browser-local OCR/privacy, mobile/evidence tests and deployment verification. Substantial verified release target 10–24-Jan-2027 remains incomplete pending primary legal/security lineage, corporate events and investor routes. No verified-history completion percentage asserted.
- Next notice-order target: serial 24, BHUTTA PRINTING AND ALLIED INDUSTRIES LTD, scrip 12081.


## Automation research update — 2026-12-14 (CSE notice serial 24: BHUTTA PRINTING AND ALLIED INDUSTRIES LTD)

- Re-inspected the live default-branch progress log and all relevant registers before editing. Starting counts confirmed from actual CSV contents: issuer verification 94 data rows; historical listing evidence 31; issuer security history 44; issuer identity evidence 64; CSE notice cohort 217. Annual-report queue remains 350 periods with 10 reviewed and 340 outstanding; IEPF issuer/form queue remains 140 checks, as recorded in the latest audit. These are coverage counts, not verified-history totals.
- Official CSE Company Database page 290 records BHUTTA PRINTING And ALLIED INDUSTRIES LTD, scrip 012081, listing date 1994-05-06, paid-up capital Rs.47,600,000 and De-listed status. The official CSE notice CSE/LD/15801/2023 dated 23-Mar-2023 includes the exact issuer/scrip at serial 24.
- Official MCA 1992 registration list page 26, entry 1490, records exact legal name BHUTTA PRINTING AND ALLIED INDUSTRIES LIMITED, CIN L22219MH1992PLC064968 and registration date 21-Jan-1992. This is historical incorporation evidence, not current master status.
- Secondary company directories report Under Liquidation. No primary liquidation petition/order, liquidator appointment or final outcome was retrieved; status remains unresolved. No ISIN, security-class/face-value evidence, RTA or NSDL/CDSL crosswalk captured. CSE De-listed status does not prove dissolution, extinguishment, payment or entitlement.
- Added VFS-0095, HLE-0032, SEC-0045 and one issuer-identity evidence row. No holder names, folio/certificate numbers, private documents or restricted investor-wise data accessed.
- Sources: https://www.cse-india.com/listi/database/290 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.mca.gov.in/Ministry/pdf/llpreg_1992.pdf#page=26 . Secondary status leads: https://www.zaubacorp.com/BHUTTA-PRINTING-AND-ALLIED-INDUSTRIES-LIMITED-L22219MH1992PLC064968 ; https://www.tofler.in/bhutta-printing-and-allied-industries-limited/company/L22219MH1992PLC064968 . Reviewed 2026-12-14.
- Data commits: issuer register 84e164606fac1bb7c6ee4686c87c9c08fd942629; historical evidence 14a0dc41a3263547a36ba77750476c679e0adcd5; security history f998c9b7dd814f445c3ad1d17155c3ea33800dca; identity evidence 00c88f80f19e1a657b7a0fa477301b94c0a7205e.
- Remaining: obtain current MCA master/certified CIN and name history; primary liquidation proceeding and final outcome; CSE original admission/security-class and operative delisting records; any ISIN and depository/RTA continuity; current investor-service route. No speculative cross-exchange or successor link created.
- Post-commit target counts: issuer 95; historical evidence 32; security history 45; identity evidence 65; CSE notice 217; annual-report periods 350 (10 reviewed, 340 outstanding); IEPF issuer/form checks 140 outstanding. Each issuer register row is not a completed legal history.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature acceptance journeys, browser-local OCR/privacy tests, mobile/evidence-display checks and verified deployment. Substantial verified target 10–24-Jan-2027 remains incomplete pending primary legal/security lineage, corporate events and investor routes. No verified-history completion percentage asserted.
- Next notice-order target: serial 25, BHUVAN TRIPURA INDUSTRIES LTD, scrip 12053.


## Automation research update — 2026-12-14 (CSE notice serial 25: BHUVAN TRIPURA INDUSTRIES LTD)

- Inspected the live default-branch progress log and the actual current research registers before edits. Last completed sequential notice entry was serial 24. CSE notice cohort is 217. Existing live register counts before this update: issuer 95, historical listing evidence 32, security history 45, identity evidence 65.
- Official CSE Company Database page 310 records BHUVAN TRIPURA INDUSTRIES LTD, scrip 012053, listing date 1995-01-20, paid-up capital Rs.150,000,000 and status De-listed. Official CSE notice CSE/LD/15801/2023 dated 23-Mar-2023 lists exact issuer/scrip at serial 25.
- Additional primary regulatory evidence: SEBI Master Circular for Stock Exchanges (compiled through 31-Mar-2012), Annexure 5, page 34, lists BHUVAN TRIPURA INDUSTRIES LTD at Annexure A row 1054, circular date 26-Dec-2001, in the table of companies shifted from trade-for-trade to normal rolling settlement. The circular's introductory conditions describe depository connectivity and dematerialisation thresholds. The table's ISIN field for this issuer is blank; no ISIN has been inferred.
- Secondary company profiles report candidate CIN L91110GJ1993PLC020268, incorporation 24-Sep-1993 and Active/unlisted status. Current MCA master/certified CIN/name history was not retrieved; these remain secondary leads only. A secondary regulatory index reports a CDSL high-pending-demat-requests public notice dated 15-Nov-2026; the underlying CDSL primary notice was not retrieved, so no claim or ledger entry is based on that lead.
- Added VFS-0096, HLE-0033, SEC-0046 (CSE scrip) and SEC-0047 (SEBI settlement-list observation), plus issuer identity evidence. No holder names, folio/certificate numbers, private documents or restricted investor-wise data accessed.
- Sources: https://www.cse-india.com/listi/database/310 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.sebi.gov.in/sebi_data/commondocs/ann5mast_p.pdf#page=34. Secondary CIN lead: https://www.zaubacorp.com/BHUVAN-TRIPURA-INDUSTRIES-LTD-L91110GJ1993PLC020268. Additional secondary regulatory lead not adopted as evidence: https://www.watchoutinvestors.com/regu_orders.asp?currentPage=2&indicted_by=CDSL&type=C . Reviewed 2026-12-14.
- Remaining: obtain current MCA master/certified CIN and name history; original CSE admission/security-class and operative exit records; original 26-Dec-2001 SEBI/exchange circular and historical ISIN; NSDL/CDSL/RTA crosswalk; current legal status and investor route. CSE De-listed and SEBI settlement-list inclusion do not establish dissolution, extinguishment, payment or entitlement.
- Expected post-commit rows: issuer 96; historical listing evidence 33; security history 47; identity evidence 66; CSE notice 217. Annual-report review queue last audited at 350 periods (10 reviewed, 340 outstanding); IEPF issuer/form checks last audited at 140 outstanding. These older queue counts were not reprocessed this run. Data-entry coverage is not fully verified legal histories.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature acceptance journeys, browser-local OCR/privacy tests, mobile/evidence display and verified deployment. Substantial verified release target 10–24-Jan-2027 remains incomplete pending primary legal/security lineage, corporate events and investor routes. No verified-history completion percentage asserted.
- Next notice-order target: serial 26, BLUE DIAMOND SECURITIES AND FINANCE LTD, scrip 12083.

- Post-commit validation follow-up: GitHub re-fetch confirmed issuer 96 rows/16 columns, historical listing evidence 33 rows/27 columns, security history 47 rows/14 columns, and identity evidence 66 rows/9 columns. All rows match their headers; no duplicate primary IDs in the first three registers; all historical/security/identity references resolve to an issuer ID. Identity evidence intentionally has repeated VFS IDs because it stores multiple source observations per issuer (11 repeated IDs), not duplicate records.
- Validation caught one missing field in HLE-0033; corrected in commit 9c6aeee7011ef4b2ed28baad0896341df2b383b0 and re-fetched. No other malformed rows remain.
- GitHub Actions for the HLE correction commit: VARTA site checks run 1226 queued; GitHub-to-GitLab mirror run 1352 pending. Neither completed; no deployment or mirror sync claim.


## Automation research update — 2026-12-14 (CSE notice serial 26: BLUE DIAMOND SECURITIES AND FINANCE LTD)

- Re-inspected the live progress log and all four relevant registers before editing. Starting rows: issuer verification 96; historical listing evidence 33; security history 47; identity evidence 66; CSE notice cohort 217. Next unfinished notice-order issuer was serial 26, scrip 12083.
- Official CSE database page 310 records BLUE DIAMOND SECURITIES And FINANCE LTD, scrip 012083, listing date 1995-08-18, paid-up capital Rs.51,500,000 and De-listed status. The official CSE notice dated 23-Mar-2023 includes the exact name/scrip at serial 26.
- Major primary-source identity and ISIN match: SEBI Chapter 7 Annexure, page 58 row 1080, records BLUE DIAMOND SECURITIES & FINANCE LTD with ISIN INE454C01017 and circular date 26-Dec-2001. FIU India government PDF (page 67, row 2462) records exact issuer name, CIN U67120WB1994PLC063672 and address P-5 Kalakar Street, Kolkata. RBI official press-release list independently records exact company/address, NBFC registration 05.01913 and cancellation date 30-Apr-1998. Exact name and matching address materially strengthen issuer identity; no name-only fuzzy join used.
- Critical distinction: RBI cancellation is cancellation of an NBFC Certificate of Registration, not proof of company dissolution, equity cancellation or shareholder payment. CSE de-listing is a separate exchange event. SEBI's ISIN record identifies the issuer-level ISIN but does not by itself prove CSE physical-certificate conversion or continuity for a particular holding.
- Updated VFS-0096 with primary CIN/ISIN evidence and distinct regulatory statuses; added HLE-0034 for the SEBI ISIN observation, SEC-0048 for ISIN INE454C01017, and an additional issuer identity source observation. No investor-wise data, holder names, folio/certificate numbers or private documents accessed.
- Sources: https://www.cse-india.com/listi/database/310 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.sebi.gov.in/sebi_data/commondocs/chapter7anna_p.pdf#page=58 ; https://fiuindia.gov.in/pdfs/downloads/NonCompliantNBFC28022026.pdf#page=67 ; https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=62735 . Reviewed 2026-12-14.
- Remaining: retrieve current MCA master/certified legal-name history and any strike-off/restoration order; obtain original CSE admission/security-class and operative delisting records; obtain issuer/RTA/NSDL/CDSL evidence connecting CSE scrip 12083 and paper certificates to ISIN INE454C01017; establish current RTA/investor-service route. No individual entitlement inferred.
- After update expected rows: issuer 96, historical evidence 34, security history 48, identity evidence 67; CSE notice cohort remains 217. These are coverage/data-entry counts, not fully verified issuer histories.
- Annual-report queue last live audit: 350 periods, 10 reviewed, 340 outstanding; IEPF issuer/form queue: 140 checks (70 IEPF-2 and 70 IEPF-4). These two queues were not re-fetched in this research unit and must be refreshed in a separate audit. Restricted investor-wise records remain excluded.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature journeys, browser-local OCR/privacy, mobile/evidence-display and deployment checks. Substantial verified target 10–24-Jan-2027 remains incomplete pending legal/security continuity, corporate events and investor routes. No verified-history completion percentage asserted.
- Next notice-order target: serial 27, BONANZA PHARMACEUTICALS LTD, scrip 12021.


### Evidence-date correction — Blue Diamond Securities & Finance Ltd (2026-12-14)
- Re-opened RBI's official press release dated 14-May-2026, “RBI cancels Certificate of Registration of 150 NBFCs”. Row 42 records Blue Diamond Securities & Finance Ltd, P-5 Kalakar Street, CoR 05.01913, **CoR issued 30-Apr-1998**, and **cancellation order date 07-Apr-2026**. The earlier research entry incorrectly described 30-Apr-1998 as the cancellation date; that was the CoR issue date. Corrected the issuer status text and recorded the cancellation order separately as SEC-0049 (effective/observed 07-Apr-2026). The RBI action is only cancellation of an NBFC Certificate of Registration under section 45-IA(6) of the RBI Act; it does not prove company dissolution, equity extinguishment, CSE delisting date or shareholder entitlement.
- Exact RBI source: https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=62735 (press release date 14-May-2026; table heading and row 42). Reviewed 2026-12-14.
- Corrected issuer register and added distinct RBI regulatory-event observations. Current company legal status and physical certificate/ISIN continuity remain unresolved.


## Automation research update — 2026-12-14 (CSE notice serial 27: BONANZA PHARMACEUTICALS LTD)

- Re-inspected live repository metadata, this progress log and all four relevant registers before editing. Starting counts: CSE notice cohort 217; issuer verification 96; historical listing evidence 34; security history 49; identity evidence 68. The previous progress entry identifies serial 27, scrip 12021, as next.
- Official CSE Company Database page 340 records BONANZA PHARMACEUTICALS LTD, scrip 012021, paid-up capital Rs.34,500,000, listing date 1997-02-26 and status De-listed. The CSE 23-Mar-2023 notice independently includes exact issuer/scrip at serial 27.
- Official MCA historical incorporation register (1986 list, page 122, row 7573) records exact name BONANZA PHARMACEUTICALS LTD., CIN U24230MH1986PLC040197 and registration date 23-Jun-1986. Exact name/CIN match is supported at incorporation level; current master/name history was not retrieved.
- Secondary company directories report status Under Liquidation and paid-up capital zero. This is retained as a lead only; no primary liquidation petition/order, liquidator appointment or final outcome was retrieved. No ISIN, later exchange code, RTA or depository continuity established.
- Added VFS-0097, HLE-0035, SEC-0050 and one identity-evidence observation. CSE notice cohort was already 217 rows and was not changed. No holder names, folio/certificate numbers, investor-wise IEPF data or private documents accessed.
- Sources reviewed 2026-12-14: https://www.cse-india.com/listi/database/340 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.mca.gov.in/Ministry/pdf/llpreg_1986.pdf#page=122 . Secondary lead: https://www.zaubacorp.com/BONANZA-PHARMACEUTICALS-LTD-U24230MH1986PLC040197 .
- Remaining: current MCA master/certified CIN and name history; primary liquidation petition/order and outcome; original CSE admission/security class and operative delisting; any ISIN and RTA/NSDL/CDSL crosswalk; current investor-service route. CSE De-listed and secondary Under Liquidation labels do not establish dissolution, extinguishment, payment or entitlement.
- After update expected counts: issuer 97; historical evidence 35; security history 50; identity evidence 69; CSE notice cohort 217. These are data-entry coverage counts, not completed issuer histories.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature journeys, browser-local OCR/privacy, mobile/evidence-display and deployment checks. Substantial verified release target 10–24-Jan-2027 remains incomplete pending legal/security continuity, corporate events and investor routes. No verified-history completion percentage asserted.
- Next notice-order target: serial 28; confirm exact row from the official CSE notice before starting the next issuer.


## Automation research update — 2026-12-14 (CSE notice serial 28: BOSS TECHNOLOGIES LTD)

- Re-inspected repository metadata, this progress log and the issuer, historical-listing, security-history and identity-evidence registers before editing. Starting rows: issuer verification 97; historical listing evidence 35; security history 50; identity evidence 69; CSE notice cohort 217. Previous entry identified serial 28 as next.
- Official CSE Company Database page 350 records BOSS TECHNOLOGIES LTD, scrip 012218, paid-up capital Rs.340,000,000, listing date 1997-02-26 and status De-listed. Official CSE notice CSE/LD/15801/2023 dated 23-Mar-2023 independently lists exact issuer/scrip at serial 28.
- MCA search returned a different entity, BOSS TECHNOLOGIES PRIVATE LIMITED, CIN U72200TG1995PTC022641, incorporated in Telangana. This is not joined to the CSE issuer: legal form, jurisdiction and exact identity do not match. No exact-issuer CIN, ISIN, successor, RTA or depository continuity was established in this unit.
- Added VFS-0098, HLE-0036 and SEC-0051. No speculative identity row was added. No investor-wise data, holder names, folio/certificate numbers or private documents accessed.
- Sources reviewed 2026-12-14: https://www.cse-india.com/listi/database/350 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 . Similar-name non-match lead: https://www.mca.gov.in/bin/dms/getdocument?mds=mw2HfVtg65y1Ztg2wFzDMw%253D%253D&type=open#page=140 (BOSS TECHNOLOGIES PRIVATE LIMITED, Telangana; not linked).
- Remaining: identify exact issuer's CIN/legal-name history from MCA/ROC primary records; obtain original CSE admission/security-class and operative delisting; establish any ISIN, RTA, NSDL/CDSL route and current company legal status. CSE delisting alone does not prove dissolution, extinguishment, payment or entitlement.
- Post-update counts expected: issuer 98; historical listing evidence 36; security history 51; identity evidence 69; CSE notice cohort 217. Data-entry counts are not fully verified issuer histories. Annual-report and IEPF queues were not reprocessed in this unit.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature acceptance journeys, browser-local OCR/privacy, mobile/evidence-display and deployment checks. Substantial verified release target 10–24-Jan-2027 remains incomplete pending primary legal/security lineage, corporate events and investor routes. No verified-history completion percentage asserted.
- Next notice-order target: serial 29, BROTHER FLORATECH INDIA LTD, scrip 12115; confirm against original CSE notice before research.


## 2026-12-14 — CSE notice serial 29: BROTHER FLORATECH INDIA LTD
- Refreshed repository before work: issuer-verification-register 98 rows; historical-listing-evidence 36; issuer-security-history 51; issuer-identity-evidence 69; CSE notice cohort 217.
- Verified against CSE profile page 350: exact issuer BROTHER FLORATECH INDIA LTD, scrip 012115, listing date 1996-09-02, paid-up capital Rs.87,072,000, status De-listed. Original CSE notice dated 23-Mar-2023 confirms serial 29 and scrip 12115.
- Additional official exchange observations: CSE Z-category list records BROTHER FLORATECH (INDIA) LTD at Nehru Place, New Delhi; DSE listed-company PDF records BROTHER FLORATECH (INDIA) LTD, code 8984; DSE suspended list records same exact name/code with suspension date 01-Apr-2003. These observations do not establish that DSE code 8984 and CSE scrip 12115 represent one continuous security.
- Secondary name/CIN lead only: ZaubaCorp lists BROTHER FLORATECH (INDIA) LIMITED as a previous name of BROTHER COMPUTERS AND SOFTWARE (INDIA) LIMITED, CIN U28991DL1986PLC025594. This is not accepted as primary legal identity; obtain MCA-certified name/CIN history before promoting the linkage.
- Added VFS-0099, HLE-0037, SEC-0052 and one identity observation. No private or investor-wise data accessed; no holder names, folio/certificate numbers or sensitive documents collected.
- Sources reviewed 2026-12-14: https://www.cse-india.com/listi/database/350 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=1 ; https://www.cse-india.com/upload/download/List%20of%20Z%20Category%20Companies%20to%20be%20delisted%20from%20CSE.html ; https://www.dseindia.org.in/list_of_companies.pdf#page=9 ; https://www.dseindia.org.in/suspended.pdf#page=6 ; https://www.zaubacorp.com/BROTHER-COMPUTERS-AND-SOFTWARE-INDIA-LIMITED-U28991DL1986PLC025594 .
- Post-update data rows: issuer 99; historical listing evidence 37; security history 52; identity evidence 70; CSE notice cohort 217. All four edited CSVs re-fetched from GitHub; header widths 16/27/14/9; every data row has matching width; no malformed rows. Identity evidence permits multiple observations per issuer, so repeated issuer IDs are intentional.
- Remaining: MCA certified CIN/name history and current master; CSE/DSE original admission and operative exit orders; security class/face value; ISIN and depository/RTA crosswalk; current legal status and investor route. Delisting/suspension does not prove dissolution, extinguishment, payment or entitlement.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature acceptance journeys, browser-local OCR/privacy, mobile/evidence display and deployment checks. Substantial verified release target 10–24-Jan-2027 remains incomplete pending primary legal/security lineage, corporate events and investor routes. No verified-history percentage asserted.
- Next notice-order target: serial 30; confirm exact name and scrip from the original CSE notice before adding a candidate.


## 2026-12-14 — CSE notice serial 30: CARBON COMPOSITES INDIA LTD

- Inspected the default branch, progress log, original 217-company CSE notice and all four core evidence registers before editing. Starting live counts: CSE notice 217; issuer verification 99; historical listing evidence 37; security history 52; identity evidence 70. Serial 30 in the original notice is CARBON COMPOSITES INDIA LTD, CSE scrip 13050.
- Official CSE database page 390 records CARBON COMPOSITES INDIA LTD, scrip 013050, listing date 1993-04-05, paid-up capital Rs.42,794,520 and status De-listed. Official CSE notice page 2 independently lists serial 30 and scrip 13050.
- Calcutta High Court original-jurisdiction cause-list page 14 (PDF page 15) records BIFR/58/1998 as “IN THE MATTER OF CARBON COMPOSITES (INDIA) LTD. (IN LIQN.)”. This establishes a court-listed matter and historical “in liquidation” styling, not the final liquidation order or present legal status.
- IIMA annual-report master index page 31 associates BSE code 526215 with CARBON COMPOSITES INDIA LTD for 1997–1999. This is a secondary cross-reference only. No official BSE admission/delisting order, ISIN or depository crosswalk was obtained; CSE 13050 and BSE 526215 are not declared the same continuous security.
- Added VFS-0100, HLE-0038, SEC-0053 and one identity-evidence observation. No CIN was invented. No speculative company identity match, successor, RTA or investor route was added. No restricted investor-wise data or personal shareholder identifiers accessed.
- Sources reviewed 2026-12-14: https://www.cse-india.com/listi/database/390 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 ; https://www.calcuttahighcourt.gov.in/Notice-Files/CL/4260#page=15 ; https://library.iima.ac.in/public/resource/Annual_Reports_1997_2021.pdf#page=31 . Secondary cross-reference must be confirmed against official BSE records.
- Remaining: obtain MCA exact-issuer CIN/name history and current master; retrieve BIFR/58/1998 orders and final liquidation outcome; verify BSE 526215 through official BSE historical records; establish security class/face value, ISIN, RTA and NSDL/CDSL investor route. CSE delisting and a court cause-list label do not prove dissolution, extinguishment, payment or entitlement.
- Post-commit GitHub re-fetch counts: issuer verification 100 rows/16 columns; historical listing evidence 38/27; security history 53/14; identity evidence 71/9. Structural checks and unique primary IDs passed (see validation below). CSE notice remains 217 rows. Data-entry counts are not fully verified issuer histories.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature journeys, browser-local OCR/privacy, mobile/evidence-display and deployment checks. Substantial verified release target 10–24-Jan-2027 remains incomplete pending primary legal/security continuity, corporate events and investor routes. No verified-history completion percentage asserted. Annual-report and IEPF queues were not refreshed in this unit.
- Next target: serial 31, CAUVERY SOFTWARE ENGINEERING SYSTEM LTD, CSE scrip 13076; reconfirm against the notice before research.


### CI evidence-quality correction — 2026-12-14

- Inspection of GitHub Actions run 1254 (commit 0656343) showed the site-check job failed in `test_security_history_records_have_traceable_sources_and_limits`: SEC-0048 (Blue Diamond ISIN) had an empty `what_it_does_not_prove` field. This was a pre-existing record from the preceding research unit, not the new serial-30 rows.
- Corrected SEC-0048 to state explicitly that the SEBI ISIN observation does not prove current ISIN status, BSE/NSE status, continuity with CSE scrip 12083 or physical certificates, current legal status, ownership, payment or entitlement. Commit: 45000209a106b393552ff8c31362e753b5e3767d.
- The failing run had 15 tests pass and one fail; no claim of passing CI. A fresh workflow run is expected from the correction commit and must be checked before treating the issue as resolved. This illustrates why each security observation must contain an explicit limitations field.
- Serial 30 research commits: VFS-0100 973ae1b4e9e7d9a8b2d4daaf536086fa37842fd6; HLE-0038 b6fadeb2565de63c6398e637ba09561fdf706f56; SEC-0053 3445b7867c8c97783f99d31286aef2632437df0f; identity evidence 06563438847f1fbdc1aa93d308acb7f5ca791491; progress log fb23c475827534faff0e2bc16566e6925c18caac.


## 2026-12-14 — CSE notice serial 31: CAUVERY SOFTWARE ENGINEERING SYSTEM LTD

- Inspected live progress log and four evidence ledgers before editing. Starting rows: issuer 100; historical listing 38; security history 53; identity evidence 71; CSE notice cohort 217. The original CSE notice identifies serial 31 as CAUVERY SOFTWARE ENGINEERING SYSTEM LTD, scrip 13076.
- Official CSE company profile (database page 370) records exact issuer, scrip 013076, listing date 1993-09-08, paid-up capital Rs.85,660,000 and status De-listed. CSE's listed-company detail page independently returns exact scrip/name. Original notice page 2 independently confirms serial 31.
- eCourts cause-list dated 14-Oct-2026 indexes “Securities and Exchange Board of India Vs. Cauvery Software Engineering System Ltd., And 2 Others”, SEBI SPL CASE/100145/2015, Mumbai City Civil Court. This is a procedural case-list lead only; no case order, charge/finding or final outcome reviewed.
- Added VFS-0101, HLE-0039, SEC-0054 and one identity observation. No CIN, ISIN, successor or RTA invented. No investor-wise data or personal shareholder identifiers accessed.
- Sources reviewed 2026-12-14: https://www.cse-india.com/listi/company/400 ; https://www.cse-india.com/listi/database/370 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 ; https://ecourtsindia.com/causelist/MH/37/1010432/2-22/14-10-2026 .
- Remaining: exact MCA CIN/name history and current master; obtain SEBI SPL CASE/100145/2015 orders/status; original CSE admission/security class and operative delisting; historical ISIN and RTA/NSDL/CDSL investor route. CSE delisting and court listing do not prove dissolution, extinguishment, payment or entitlement.
- Expected rows after this unit: issuer 101; historical evidence 39; security history 54; identity evidence 72; CSE notice cohort 217. These are data-entry counts, not fully verified issuer histories. Annual-report and IEPF queues not refreshed in this unit.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature acceptance journeys, browser-local OCR/privacy, mobile/evidence display and deployment checks. Substantial verified target 10–24-Jan-2027 remains incomplete pending primary legal/security continuity, corporate events and investor routes. No verified-history completion percentage asserted.
- Next notice-order target: serial 32, CAWNPORE SUGAR WORKS LTD, scrip 13020; reconfirm original notice before research.


## 2026-12-14 — CSE notice serial 32: CAWNPORE SUGAR WORKS LTD

- Inspected live default-branch progress log and all four evidence ledgers before editing. Starting counts: CSE notice 217; issuer 101; historical listing 39; security history 54; identity observations 72. Original CSE notice page 2 confirms serial 32, scrip 13020, CAWNPORE SUGAR WORKS LTD.
- Official CSE listed-company profile identifies scrip 13020, listing 28-Feb-1997, trading status SUSPENDED, paid-up capital 3,600,000, registered office Sutherland House, 16/8 Civil Lines, Kanpur, and names UPSE as another exchange. Official CSE database page 370 identifies same scrip/name, listing 1997-02-26 and status De-listed. Both dates/statuses retained as conflicting source observations; neither silently overrides the other.
- MCA historical registration register page 3, entry 82, records CAWNPORE SUGAR WORKS LIMITED, CIN U15421UP1894PLC000019, incorporation 03-Apr-1894. Exact name/CIN link is supported by the government-hosted historical register; current legal status requires current MCA master/certified status evidence.
- NCLT Kolkata Bench-I order in IA 249/KB/2020 and IA 1049/KB/2021 in CP 221/KB/2018 (pronounced June 2022; PDF pages 1–6) identifies JHV Distilleries and Sugar Mills Ltd as the corporate debtor/liquidating entity and Cawnpore Sugar Works Ltd as the sick company under a BIFR scheme. The order explains JHV had been appointed promoter of Cawnpore under a revival scheme and discusses assets of Cawnpore. It does NOT say Cawnpore itself entered liquidation. This distinction is explicitly preserved.
- Added VFS-0102, HLE-0040, SEC-0055 and one identity observation. No speculative ISIN, face value, security class, successor, RTA or investor route added. No restricted investor-wise data or personal shareholder identifiers accessed.
- Sources reviewed 2026-12-14: https://www.mca.gov.in/Ministry/pdf/llpreg_1980.pdf#page=3 ; https://www.cse-india.com/listi/company/400 ; https://www.cse-india.com/listi/database/370 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 ; https://ibbi.gov.in/uploads/order/e0b66b46a6099264ecfa590bea35aa41.pdf#page=3 . Secondary current-status lead only: https://www.zaubacorp.com/CAWNPORE-SUGAR-WORKS-LIMITED-U15421UP1894PLC000019 .
- Remaining: retrieve current MCA master/certified legal status and name history; original CSE/UPSE admission, security class and operative exit records; reconcile CSE date (26-Feb vs 28-Feb-1997) and status (database De-listed vs profile SUSPENDED); retrieve BIFR revival scheme and subsequent orders; establish ISIN, RTA and NSDL/CDSL investor route. Secondary directories report Strike Off, but current MCA master was not retrieved. CSE exit does not prove dissolution, extinguishment, payment or entitlement.
- Expected post-update rows: issuer 102; historical listing 40; security history 55; identity observations 73; CSE notice cohort 217. These are data-entry counts, not fully verified issuer histories. Annual-report and IEPF queues not refreshed.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature acceptance journeys, browser-local OCR/privacy, mobile/evidence-display and deployment checks. Substantial verified target 10–24-Jan-2027 remains incomplete pending primary legal/security continuity, corporate events and investor routes. No verified-history completion percentage asserted.
- Next target: serial 33, CHAIN IMPEX LTD, CSE scrip 13059; reconfirm against original notice before research.


## 2026-12-14 — CSE notice serial 33: CHAIN IMPEX LTD

- Inspected live progress log and all four evidence ledgers. Starting rows: issuer 102; historical listing 40; security history 55; identity evidence 73; CSE notice cohort 217. Original CSE notice page 2 confirms serial 33, scrip 13059, CHAIN IMPEX LTD.
- Official CSE listed-company profile (company/400) returns exact name/scrip 13059, paid-up capital Rs.36,996,000, CIN NA, initial listing date 0000-00-00 and trading status SUSPENDED. CSE database page 410 independently identifies exact name/scrip 013059, paid-up capital Rs.36,996,000, listing date 1994-02-05 and status De-listed. Preserve profile/database date and status discrepancies.
- Added VFS-0103, HLE-0041, SEC-0056 and one identity observation. No CIN, ISIN, successor, RTA or investor route invented. No restricted investor-wise data or personal shareholder identifiers accessed.
- Sources reviewed 2026-12-14: https://www.cse-india.com/listi/company/400 ; https://www.cse-india.com/listi/database/410 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2.
- Remaining: obtain MCA exact-name CIN/name history and current master; original CSE admission/security-class and operative exit records; reconcile profile's 0000-00-00 date/SUSPENDED status with database's 1994-02-05/De-listed observations; establish ISIN, RTA and NSDL/CDSL route. Exchange status does not prove dissolution, extinguishment, payment or entitlement.
- Post-update counts: issuer 103; historical listing 41; security history 56; identity evidence 74; CSE notice 217. These are data-entry counts, not fully verified issuer histories. Annual-report and IEPF queues not refreshed.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature journeys, browser-local OCR/privacy, mobile/evidence display and deployment checks. Substantial verified target 10–24-Jan-2027 remains incomplete pending primary legal/security continuity, corporate events and investor routes. No verified-history completion percentage asserted.
- Next target: serial 34, CHINAR EXPORTS LTD, CSE scrip 13179; reconfirm against original notice before research.

## 2026-12-14 — CSE notice serial 34: CHINAR EXPORTS LTD

- Inspected the live default-branch progress log and all four evidence ledgers before editing. Starting data-entry counts: issuer 103; historical listing 41; security history 56; identity observations 74; original CSE notice cohort 217. The original CSE notice page 2 confirms serial 34, scrip 13179, CHINAR EXPORTS LTD.
- Official CSE listed-company profile (company/420) records exact name/scrip 13179, CIN NA, initial listing 18-Jun-1994, trading status SUSPENDED, non-compliant status, paid-up-capital field 99,800,000 and registered office at 13th Floor, Ambadeep, 14 Kasturba Gandhi Marg, New Delhi 110001. Official CSE database page 420 records exact name/scrip 013179, listing 1994-06-16, paid-up capital Rs.99,800,000 and status De-listed. The original CSE 217-company notice independently lists serial 34/scrip 13179. CSE's Z-category list also shows the exact issuer/scrip and address.
- Preserved the two-day listing-date discrepancy (18-Jun-1994 vs 16-Jun-1994) and status discrepancy (profile SUSPENDED vs database De-listed). The CSE profile reports CIN NA. No MCA legal identity, security class/face value, ISIN, successor, RTA or depository continuity was established in this unit.
- Added VFS-0104, HLE-0042, SEC-0057 and one identity observation. Also repaired the pre-existing HLE-0041 missing conflicts_or_gaps field; its data was preserved and the 27-column ledger was revalidated. No speculative CIN/ISIN, legal status, payment or entitlement claim added. No restricted investor-wise data or personal shareholder identifiers accessed.
- Sources reviewed 2026-12-14: https://www.cse-india.com/listi/company/420 ; https://www.cse-india.com/listi/database/420 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 ; https://www.cse-india.com/upload/download/List%20of%20Z%20Category%20Companies%20to%20be%20delisted%20from%20CSE.html .
- Remaining: obtain exact-name MCA current master and certified CIN/name history; original CSE admission, security class/face value and operative exit; later exchange/ISIN and RTA/NSDL/CDSL crosswalk; reconcile profile/database listing date and status. CSE De-listed/SUSPENDED labels do not establish dissolution, extinguishment, payment or entitlement.
- Post-update counts: issuer 104; historical listing 42; security history 57; identity observations 75; CSE notice cohort 217. These are data-entry counts, not fully verified issuer histories. Annual-report and IEPF queues were not refreshed in this unit.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature acceptance journeys, browser-local OCR/privacy, mobile/evidence display and deployment checks. Substantial verified target 10–24-Jan-2027 remains incomplete pending primary legal/security continuity, corporate events and investor routes. No verified-history completion percentage asserted.
- Next notice-order target: serial 35, CILSON FINANCE AND INVESTMENT LTD, scrip 13069; reconfirm against the original notice before research.


## 2026-12-14 — CSE notice serial 35: CILSON FINANCE AND INVESTMENT LTD

- Inspected the live default-branch progress log and the four relevant evidence ledgers before editing. Starting counts from the prior recorded checkpoint: issuer 104; historical listing 42; security history 57; identity observations 75; CSE notice cohort 217.
- Reconfirmed the original CSE notice CSE/LD/15801/2023 dated 23-Mar-2023: serial 35, scrip 13069, CILSON FINANCE And INVESTMENT LTD. Official CSE company profile identifies scrip 13069, initial listing 05-Aug-1995, CIN NA, SUSPENDED status and paid-up capital Rs.31,941,000. Official CSE database records scrip 013069, listing 1995-08-03 and status De-listed. The two-day date difference and profile/database status difference are retained.
- MCA-hosted NBFC company register row 5429 records CILSON FINANCE AND INVESTMENTS LIMITED (plural), CIN L65921DL1994PLC056823, incorporation 10-Jan-1994 and registered office E-2/3 Malviya Nagar, New Delhi. This is a strong CIN/legal-name candidate, but the singular/plural name discrepancy remains open pending certified MCA name history/current master.
- SEBI's primary section 11/11B order in the matter of CILSON FINANCE AND INVESTMENT LIMITED (dated 27-Dec-2002) states a public issue of 10,00,000 equity shares of Rs.10 each; prospectus listing applications to Delhi, Bombay, Magadh and Calcutta; shares listed including at Delhi Stock Exchange; CSE suspension effective 31-Mar-2000; and a five-year capital-market access direction. The order records a vanishing-company finding based on non-compliance/non-traceability. It does not establish dissolution, extinguishment of shares, payment, holder entitlement or present legal status.
- Added VFS-0105, HLE-0043, SEC-0058 and one issuer-identity evidence observation. CSE notice/profile/database, SEBI order and MCA-hosted CIN register are linked in the ledgers. No ISIN, successor, RTA, depository continuity or investor route was invented. No restricted investor-wise data or personal shareholder identifiers were accessed.
- Validation: preserved all prior ledger rows; appended rows use the existing schemas (issuer 16 fields; HLE 27; security history 14; identity evidence 9). Follow-up re-fetch and full CSV row/key validation are recorded below.
- Sources reviewed 2026-12-14: https://www.mca.gov.in/LLP/dca/RegulatoryRep/pdf/Nbfc_Companies_6nov2008.pdf#page=151 ; https://www.sebi.gov.in/sebi_data/attachdocs/1300775068498.pdf ; https://www.cse-india.com/listi/company/420 ; https://www.cse-india.com/listi/database/410 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 .
- Remaining: current MCA master and certified name/CIN history; original CSE, DSE, BSE and Magadh admission/operative exit evidence; security class/face value confirmation beyond the SEBI public-issue terms; later exchange code, ISIN, RTA and NSDL/CDSL crosswalk; current legal status and investor-service route. CSE listing dates remain discrepant (05-Aug vs 03-Aug-1995); profile says SUSPENDED while database says De-listed; no issuer-specific operative CSE delisting date is established by the group notice.
- Post-update data-entry counts: issuer 105; historical listing 43; security history 58; identity observations 76; CSE notice cohort 217. These are ledger rows, not issuer histories fully verified. No fully verified-history percentage is asserted. Annual-report and IEPF queues were not refreshed in this unit.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending all five feature acceptance journeys, browser-local OCR/privacy, mobile/evidence display and verified deployment. Substantial verified target 10–24-Jan-2027 remains incomplete pending primary legal/security continuity, material corporate events and investor routes.
- Next notice-order target: serial 36, CILSON ORGANICS LTD, scrip 13326; reconfirm against the original CSE notice before research.
- Post-commit validation completed by re-fetching all four edited CSVs from the GitHub default branch: issuer verification 105 data rows/16 columns; historical listing 43/27; security history 58/14; identity evidence 76/9. All rows match their headers; zero exact duplicate full rows in each ledger. Repeated VARTA IDs in the identity-observation ledger are intentional because it stores multiple observations per issuer; it has no unique record-ID column. All four re-fetched files end with the new VFS-0105 evidence rows.
- GitHub Actions follow-up: the push run for the research commit completed the VARTA site-check job with failure before HTML/mobile checks, because the existing SEC-0049 RBI CoR-cancellation evidence row had an empty `what_it_does_not_prove` field. Repaired SEC-0049 with an explicit limitation separating RBI registration cancellation from company dissolution, equity delisting, security continuity, payment, ownership and entitlement. Re-fetched and revalidated the security-history CSV: 58 rows, 14 columns, no malformed rows or exact duplicate rows. A fresh workflow run for the repair commit was not returned by the Actions lookup; therefore the fix is not yet CI-confirmed. The GitLab mirror run observed for the earlier push remained queued at last check; no mirror sync is claimed. GitHub Pages URL could not be fetched by the available public-page check, so deployment is unverified.


## 2026-12-14 — CSE notice serial 36: CILSON ORGANICS LTD

- Inspected the live progress log and issuer, historical-listing and identity evidence ledgers before editing. Prior recorded counts: issuer 105; historical listing 43; security history 58; identity observations 76; CSE notice cohort 217.
- Reconfirmed CSE notice CSE/LD/15801/2023 dated 23-Mar-2023: serial 36, scrip 13326. CSE issuer profile identifies CILSON ORGANICS LTD, scrip 13326, initial listing 02-Mar-1997, CIN NA, trading SUSPENDED and registered office New Dak Bungalow Road, Patna.
- MCA's official 1988 registration register (row 907) records CILSON ORGANICS LIMITED, CIN U15130BR1988PLC002834, incorporated 20-Jan-1988. MCA's 06-Nov-2008 vanishing-companies list (row 4) independently records Cilson Organics Ltd., New Dak Banglow Road, Patna, the same incorporation date and issue size ₹8 crore. Exact issuer name, date and address provide a strong legal-identity candidate link; current MCA master and certified name history remain outstanding.
- Added VFS-0106, HLE-0044 and one issuer-identity observation. No ISIN, successor, RTA, depository continuity, current legal status or investor route was invented. CSE's SUSPENDED profile status and the 2023 group notice are recorded separately; neither is treated as proof of dissolution or extinguished shares.
- Sources reviewed 2026-12-14: https://www.cse-india.com/listi/company/420 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 ; https://www.mca.gov.in/Ministry/pdf/llpreg_1988.pdf#page=16 ; https://www.mca.gov.in/LLP/dca/RegulatoryRep/pdf/Vanishing_Companies_6nov2008.pdf#page=1 .
- Remaining: current MCA master/certified CIN and name history; original CSE admission, security class/face value and operative issuer-specific exit; ISIN and BSE/NSE successor crosswalk; issuer/RTA/NSDL/CDSL route; court/NCLT and present legal status checks.
- Post-update data-entry counts: issuer 106; historical listing 44; security history remains 58; identity observations 77; CSE notice cohort 217. Counts are ledger rows, not fully verified issuer histories. Annual-report and IEPF queues were not refreshed in this unit. No fully verified-history percentage asserted.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending all five feature acceptance journeys, browser-local OCR/privacy, mobile/evidence display and verified deployment. Substantial verified target 10–24-Jan-2027 remains incomplete pending primary legal/security continuity, material corporate events and investor routes.
- Next notice-order target: serial 37, CODURAS EXPORTS LTD, scrip 13096; reconfirm against original CSE notice before research.
- GitHub Actions latest returned data includes the earlier site-check run failure on commit 4a9b1b5; no later VARTA site-check success was confirmed in this unit. Pages deployment and GitLab mirror sync not verified.

## 2026-12-14 — CSE notice serial 37: CODURAS EXPORTS LTD

- Re-inspected the live progress log and canonical ledgers before writing. Starting data-row counts (blank trailing lines excluded): issuer verification 106 rows/16 columns; historical listing 44/27; security history 58/14; identity observations 77/9; company-history events 27/20; original CSE Rule 21(2)(b) notice cohort 217 rows. Confirmed the exact CSE cohort row: serial 37, scrip 13096, CODURAS EXPORTS LTD.
- Official CSE listed-company profile page 440 records scrip 13096, exact issuer name, CIN NA, initial listing 20-Jan-1996, trading SUSPENDED, paid-up capital Rs.88,500,000 and registered office Survey No.402 (P.B.No.4), Bhangir Village & Mandal, Nalgonda, Andhra Pradesh. Official CSE database page 440 records scrip 013096, exact issuer name, listing 1996-01-18, status De-listed and same paid-up capital. Preserve the two-day date discrepancy and conflicting statuses.
- Official MCA AP-to-Telangana reorganisation register (PDF page 66, row 2888) identifies CODURAS EXPORTS LIMITED and maps prior CIN L51909AP1984PLC005202 to Telangana CIN L51909TG1984PLC005202. This directly supports the legal-name/CIN continuity and was added as two CIN identifier observations plus a company-history event. It is a state-reorganisation database crosswalk as at 02-Jun-2014, not a certified name-change document.
- Secondary company-information sources report former name SILIZIUM KARBIOL LTD and status Under Liquidation. These are recorded only as leads in the issuer assessment, not as verified aliases or legal status. No primary name-change certificate, winding-up order, ISIN, security class/face value, successor, RTA or investor route was established in this unit.
- Added VFS-0107, HLE-0045, SEC-0059 and SEC-0060, one identity observation and EVT-0028. No restricted investor-wise data or personal shareholder identifiers accessed; no entitlement inference made.
- Sources reviewed 2026-12-14: https://www.cse-india.com/listi/company/440 ; https://www.cse-india.com/listi/database/440 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 ; https://www.mca.gov.in/Ministry/pdf/AP_to_TG.pdf#page=66 ; secondary leads only: https://www.zaubacorp.com/CODURAS-EXPORTS-LIMITED-L51909TG1984PLC005202 ; https://www.tofler.in/coduras-exports-limited/company/L51909TG1984PLC005202 .
- Remaining: obtain current MCA master and certified name/CIN history; verify the reported SILIZIUM KARBIOL LTD former name through primary MCA filings; find official winding-up/liquidation order and current Official Liquidator status; establish security class/face value, ISIN, later BSE/NSE listing, RTA/NSDL/CDSL route; obtain original CSE admission/exit and reconcile the CSE date/status discrepancy.
- Post-update data-entry counts: issuer 107; historical listing 45; security history 60; identity observations 78; company-history events 28; CSE notice cohort 217. Counts exclude trailing blank lines and are ledger entries, not fully verified issuer histories. Annual-report and IEPF queues were not refreshed in this unit. No fully verified-history percentage asserted.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending all five feature acceptance journeys, browser-local OCR/privacy, mobile/evidence display and verified deployment. Substantial verified target 10–24-Jan-2027 remains incomplete pending primary legal/security continuity, material corporate events and investor routes.
- Next notice-order target: serial 38, CRYSTAL CREDIT CORPORATION LTD, scrip 13086; reconfirm against the original CSE notice before research.

## 2026-12-14 — CSE notice serial 38: CRYSTAL CREDIT CORPORATION LTD

- Re-inspected live progress log and canonical registers. Prior counts: issuer 107; historical listing 45; security history 60; identity observations 78; company-history events 28; CSE notice cohort 217.
- Reconfirmed CSE notice CSE/LD/15801/2023 serial 38/scrip 13086. CSE database identifies CRYSTAL CREDIT CORPORATION LTD, scrip 013086, De-listed, listing 1995-06-15, paid-up capital Rs.71,005,400.
- NSDL June 2003 publication (page 1) identifies Crystal Credit Corporation Limited (CCCL), ISIN INE036C01012, and reports that Delhi High Court ordered winding up on 20-Nov-2002 and appointed a Provisional Official Liquidator. It records 164 demat requests for 2,89,350 shares pending on 22-May-2003 and references NSDL Circular NSDL/PI/2003/0837. These aggregate historical counts are not current holder data or entitlement evidence.
- Official Delhi OL public-notice index lists CP 389/2001 proceedings, including sale notices dated 12-Nov-2019, 17-Dec-2020 and 16-Nov-2021; sale notice/order/terms dated 09-Dec-2022; and a general notice dated 12-Aug-2024. Latest final liquidation/distribution status remains unverified.
- Added VFS-0108, HLE-0046, SEC-0061, one identity observation and EVT-0029. No CIN, successor, RTA, current ISIN status, final dissolution/distribution or individual entitlement inferred. No restricted investor-wise data accessed.
- Sources: https://www.cse-india.com/listi/database/480 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 ; https://nsdl.com/nsdl/2024-07/june-2003.pdf#page=1 ; https://delhiol.com/Web/aspx/Public-Notices.aspx ; https://delhihighcourt.nic.in/files/causelistfiles_archive/CauseListFile_337ZXCA8.PDF#page=103 .
- Remaining: original winding-up order and latest CP 389/2001 OL inventory, sale, contributory/claims and distribution orders; certified MCA CIN/name history; original CSE admission/operative exit; issuer-to-ISIN master; current RTA/depository status and lawful shareholder inquiry route.
- Updated ledger counts: issuer 108; historical listing 46; security history 61; identity observations 79; company-history events 29; CSE notice cohort 217. These are data-entry counts, not fully verified issuer histories. Annual-report and IEPF queues not refreshed. No verified-history percentage asserted.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature acceptance journeys, browser-local OCR/privacy, mobile/evidence display and verified deployment. Substantial verified target 10–24-Jan-2027 remains incomplete pending legal/security continuity, material corporate events and investor routes.
- Next notice-order target: serial 39, DAMANIA CAPITAL MARKETS LTD, scrip 14033; reconfirm against original CSE notice.
- GitHub Pages deployment, Actions success for this sequence, and GitLab mirror synchronization were not verified.
- Post-commit validation note (2026-12-14): re-fetched all five changed CSVs. Verified row counts/schema: issuer verification 108/16, historical listing 46/27, security history 61/14, identity observations 79/9, company-history events 29/20; all rows match headers and unique record IDs in the first four record-ID keyed ledgers. Identity evidence intentionally permits multiple observations per VARTA ID. One HLE row was corrected after the first validation pass; final re-fetch confirms 46 rows, 27 columns and zero malformed rows. Progress log re-fetched with serial-38 entry. GitHub Actions push lookup for the final data correction returned no run; the earlier observed GitLab mirror workflow remained pending on its preceding commit. No Pages or mirror success claimed.

## 2026-12-15 — CSE notice serial 39: DAMANIA CAPITAL MARKETS LTD

### Repository inspection before changes
- Inspected default-branch repository metadata, root tree, latest commits, Actions runs, progress log and issuer-verification, historical-listing, security-history, identity-evidence and CSE notice registers.
- Confirmed the CSE 23-Mar-2023 notice cohort contains 217 data rows. Existing latest issuer ID was VFS-0108; next sequence VFS-0109.
- Pre-change data rows: issuer verification 108; historical listing 46; security history 61; identity observations 79; company-history events 29; CSE notice cohort 217.

### Research completed
- CSE official database page 460: exact issuer DAMANIA CAPITAL MARKETS LTD, scrip 014033, listing date 06-Mar-1995, paid-up capital Rs.190,000,000 and database label De-listed.
- CSE 23-Mar-2023 notice: serial 39, scrip 14033.
- DSE official listed-company PDF dated 04-Jan-2013: exact issuer at row 536 with DSE code 8082. This is a separate exchange observation; no security/ISIN join to CSE 14033 is assumed.
- MCA Pune defaulting-companies PDF page 23/row 1462: exact company name and registration number 41482. Candidate CIN U99999MH1986PLC041482, incorporation date and Active/unlisted status appear only in secondary MCA-derived profiles in this pass and remain provisional pending current primary MCA master/certified history.
- A secondary index surfaced a SEBI order dated 17-Jul-2015 concerning the company. The primary order was not retrieved; no conclusion about its legal effect is recorded.

### Files changed
- issuer-verification-register.csv — added VFS-0109 with exchange evidence and explicit CIN/status limitations.
- historical-listing-evidence.csv — added HLE-0047 for CSE listing observation.
- issuer-security-history.csv — added SEC-0062 (CSE scrip 14033) and SEC-0063 (DSE code 8082), kept separate.
- issuer-identity-evidence.csv — added MCA exact-name/registration-number observation and labelled secondary CIN candidate.
- progress-log.md — this dated entry.

### Validation expectations
- Expected final data rows: issuer verification 109; historical listing 47; security history 63; identity observations 80; company-history events 29; CSE notice cohort 217.
- Validate CSV field counts against headers, unique record IDs, exact VARTA-ID joins and re-fetch every edited file. Identity observations intentionally permit multiple observations per VARTA ID.
- Counts represent data-entry coverage, not fully verified issuer histories. Damania is not fully verified: current CIN/legal status, security class, effective CSE/DSE exits, ISIN, RTA and investor route remain open.

### Next actions and milestones
1. Retrieve primary SEBI order dated 17-Jul-2015 and determine exact directions, parties and operative effect.
2. Obtain current MCA master and certified CIN/name history for registration number 41482.
3. Retrieve CSE/DSE admission and exit documents, security class/face value and issuer-to-ISIN depository record.
4. Establish current RTA and lawful issuer/depository investor inquiry route.
5. Next notice target: serial 40, DEWAN STEELS LTD, scrip 14044.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature journeys, browser-local OCR/privacy validation, mobile/evidence usability and verified deployment.
- Substantial verified release target 10–24-Jan-2027 remains incomplete pending legal/security continuity, material corporate events, current legal status and investor routes.
- No completion percentage asserted without a verified-history denominator and feature acceptance evidence.
### Final re-fetch validation — 2026-12-15
- Re-fetched all four edited CSV ledgers from GitHub after the HLE-0047 field-count correction.
- Final exact data-row counts: issuer verification 109 (16 columns); historical listing evidence 47 (27 columns); issuer security history 63 (14 columns); issuer identity observations 80 (9 columns); company-history events 29 (not edited); CSE notice cohort 217 (not edited).
- All four re-fetched CSVs have zero malformed non-empty rows. All issuer/listing/security joins for the new VFS-0109 row resolve exactly. Record IDs SEC-0062, SEC-0063 and HLE-0047 are unique in their respective keyed ledgers. Identity evidence is an observation ledger and intentionally permits multiple observations per VARTA ID.
- A first validation pass caught HLE-0047 missing its final last_reviewed field; corrected in commit 44f5796e662c8011c33d9cd70e1519c52570bd30 and re-fetched successfully. Existing blank physical lines in two legacy CSVs are ignored by the non-empty-row validator; they are not counted as data rows.
- The latest mirror workflow was observed pending on the immediately preceding progress commit; final post-correction workflow result must be checked separately. Pages deployment is not verified. GitLab public project lookup was unavailable through the GitHub-only connector.


## 2026-12-15 — CSE notice serial 40: DEWAN STEELS LTD

### Repository inspection and research
- Inspected the current default-branch repository, progress log, CSE notice register, issuer verification, historical listing, security history and identity-evidence ledgers before editing. The notice cohort contains 217 data rows; prior issuer/listing/security/identity/event rows were 109/47/63/29/80 respectively.
- Official CSE company database page 520 identifies DEWAN STEELS LTD, scrip 014044, database listing date 1994-11-17, paid-up capital Rs.138,952,000 and status De-listed.
- Separate official CSE issuer profile page 520 reports initial listing 19-Nov-1994, trading status Suspended, paid-up capital Rs.138,952,000 and UPSE as another exchange. The two CSE records conflict on date and status; both observations are preserved.
- Official CSE notice CSE/LD/15801/2023 includes serial 40/scrip 14044.
- Primary MCA 1983 registration list (page 40, row 2796) records exact DEWAN STEELS LIMITED, CIN U25113UP1983PLC018905, registered 26-Mar-1983. MCA Kanpur 2017 director-disqualification register (page 78, rows 1931–1933) independently repeats the company name/CIN and labels the company Active in that historical register. This does not establish current legal status.
- Important false-match guard: MCA's same-day 1983 registration list separately records DEWAN STEEL PRIVATE LIMITED, CIN U27310DL1983PTC015447. It is a distinct Delhi company and must not be joined to CSE scrip 14044 by name similarity.
- Secondary MCA-derived profiles report paid-up capital Rs.138,916,000 and current Active/unlisted status; this differs from CSE Rs.138,952,000 and is not treated as current primary proof.

### Files changed and committed
- issuer-verification-register.csv — VFS-0110.
- historical-listing-evidence.csv — HLE-0048.
- issuer-security-history.csv — SEC-0064.
- issuer-identity-evidence.csv — primary MCA identity observation for VFS-0110.
- No company-history event added: no merger, name-change, succession or corporate-action event was established in this run.
- Sources: https://www.cse-india.com/listi/database/520 ; https://www.cse-india.com/listi/company/520 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 ; https://www.mca.gov.in/Ministry/pdf/llpreg_1983.pdf#page=40 ; https://www.mca.gov.in/Ministry/pdf/DisqualifiedDirectorsKanpurSearchable19092017.pdf#page=78 .

### Outstanding verification
- Current MCA master/certified CIN and legal-status history.
- Original CSE admission, suspension and operative delisting orders to resolve 17-Nov vs 19-Nov 1994 and De-listed vs Suspended conflict.
- UPSE admission/exit and security identity; CSE profile's UPSE mention alone is not a second-exchange listing proof.
- Security class, face value, ISIN, depository master, BSE/NSE successor, RTA and lawful current shareholder inquiry route.
- No individual investor data accessed; no holder entitlement inferred.

### Post-edit validation and release gates
- Expected new data rows: issuer verification 110; historical listing 48; security history 64; identity observations 81; company-history events 29; CSE notice cohort 217.
- Re-fetch all four edited CSVs and validate field counts, record IDs and exact VARTA-ID joins before treating the run as validated.
- Expanded usable release target 20–23-Dec-2026 remains unaccepted pending five feature acceptance journeys, browser-local OCR/privacy validation, mobile/evidence usability and verified deployment. Substantial verified release target 10–24-Jan-2027 remains incomplete pending issuer/security continuity, material corporate events and current investor routes. Data-entry counts are not verified-history completion percentages.
- GitHub Pages, Actions success for final commits and GitLab mirror synchronization must be checked independently; no success is assumed.


## Research run — 15 December 2026 — CSE notice serial 41

### DHAR INDUSTRIES LTD (CSE scrip 14129)
- Re-inspected the live repository progress log and all four working CSV ledgers before editing. Pre-edit data rows: issuer verification 110; historical listing evidence 48; security history 64; identity observations 81; company-history events 29; CSE notice cohort 217.
- CSE's live company database record for DHAR INDUSTRIES LTD (scrip 014129) reports listing date 17-Nov-1994, paid-up capital Rs.95,007,000 and status De-listed. CSE's 23-Mar-2023 Rule 21(2)(b) notice lists the company at serial 41/scrip 14129.
- SEBI's official ISIN directory independently lists DHAR INDUSTRIES LIMITED as equity fully paid-up, ISIN INE065301017, status ACTIVE. This is an issuer-name/ISIN observation only. No CIN or issuer/depository document linking this ISIN to CSE scrip 14129 was retrieved; therefore no automatic join was made.
- A secondary regulatory-order index surfaced a BSE compulsory-delisting entry dated 11-Oct-2004 for DHAR INDUSTRIES LTD, with old name DHAR ISPAT LTD. This is a research lead, not primary evidence; it is not used to establish alias, CIN, or ISIN continuity.
- Important status distinction: SEBI ISIN directory status ACTIVE does not override CSE's historical De-listed status. They may concern different security/exchange dimensions; current legal and security status remains unresolved.

### Files changed
- issuer-verification-register.csv — VFS-0111 (provisional security lead; no CIN assigned).
- historical-listing-evidence.csv — HLE-0049 (CSE issuer/scrip observation only).
- issuer-security-history.csv — SEC-0065 (SEBI ISIN observation kept separate pending identity bridge).
- No identity-evidence or company-history event added: no primary CIN, name-change, merger, successor or effective corporate-action evidence was established.

### Sources retrieved 15-Dec-2026
- CSE Company Database — https://www.cse-india.com/listi/database/500 — exact issuer/scrip, date, capital and exchange status.
- CSE Rule 21(2)(b) notice dated 23-Mar-2023 — https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 — serial 41/scrip 14129.
- SEBI ISIN_D directory — https://www.sebi.gov.in/isin/isin_d.html — DHAR INDUSTRIES LIMITED, INE065301017, equity fully paid-up, status ACTIVE.
- Secondary lead only: https://watchoutinvestors.com/regu_orders.asp?currentPage=1703&indicted_by=BSE&type=C — reported BSE compulsory-delisting entry dated 11-Oct-2004 and former-name lead DHAR ISPAT LTD; original BSE order not retrieved.

### Post-edit validation
- Expected rows: issuer verification 111; historical listing evidence 49; security history 65; identity observations 81; company-history events 29; CSE notice cohort 217.
- Validate all appended row widths, IDs, exact VARTA-ID joins, and re-fetch each edited file from GitHub before considering this run complete.
- Current MCA master/CIN, original CSE and BSE orders, ISIN-to-CSE bridge, security face value/class, RTA and investor route remain unresolved. No investor-wise records or holder data accessed.

### Release acceptance status
- Expanded usable release target 20–23-Dec-2026: not accepted; five feature journeys, browser-local OCR/privacy, mobile usability, evidence display and deployment verification remain open.
- Substantial verified release target 10–24-Jan-2027: incomplete; CSE issuer/security lineage, legal status, material events and lawful investor routes remain open. Row counts are data-entry coverage, not verified issuer-history completion.
- GitHub Actions/Pages and GitLab mirror status require separate returned evidence; no deployment or mirror success is assumed.


### Final validation — 15 December 2026
- Re-fetched all five CSV ledgers from GitHub after correcting VFS-0111 and HLE-0049. The malformed appended rows were repaired; the historical-listing blank line was removed. The issuer-identity ledger permits multiple evidence observations per VARTA ID.
- Current row counts: issuer verification 111; historical listing evidence 49; security history 65; identity observations 81; company-history events 29; CSE notice cohort 217.
- VFS-0111 has no CIN and no established CSE-to-ISIN identity bridge. No current legal status, successor, RTA route or holder entitlement is inferred.

- Additional schema recheck caught one remaining missing empty field in HLE-0049; inserted the missing `later_isin` placeholder at column 16. Re-fetched row now has all 27 columns. Final validation is based on the latest refetch, not the earlier intermediate check.


## 15 December 2026 — CSE notice serial 42: Diaruza Exports

- Inspected canonical repository state and progress log before research. Previous counts: issuer verification 111; historical listing evidence 49; security history 65; identity observations 81; company-history events 29; CSE notice cohort 217.
- Primary CSE database page (database/520, entry lines 681–691) identifies DIARUZA EXPORTS LTD, scrip 014036, status De-listed, paid-up capital Rs.33,683,000 and listing date 26-Feb-1997. CSE notice CSE/LD/15801/2023 dated 23-Mar-2023 identifies it as serial 42, scrip 14036.
- Added VFS-0112, HLE-0050 and SEC-0066. Added a separate identity observation for secondary candidate CIN U51900MH1988PLC049295; explicitly provisional, not verified. Secondary profile reports previous name DIARUZA EXPORTS PVT LTD, inactive for e-filing/unlisted and paid-up capital Rs.0, while CSE reports Rs.33,683,000. Secondary page conflicts on incorporation date (19-Dec-1988 narrative versus 19-Oct-1988 basic details). No merger, ISIN, current legal status, RTA or holder entitlement inferred.
- CSE notice and database page inspected directly; secondary company profile treated only as a lead. MCA CDM portal is CAPTCHA-gated; no bypass attempted.
- Final counts: issuer verification 112; historical listing evidence 50; security history 66; identity observations 82; company-history events 29; CSE notice cohort 217. Counts reflect data-entry, not fully verified issuer histories.
- Four changed CSVs were re-fetched after sequential commits; appended records checked against header widths and IDs. No company-history event added because no material corporate event has primary evidence.
- Remaining: current MCA master and certified name/capital history; original CSE admission/exit order; security class/face value; NSDL/CDSL ISIN crosswalk; RTA and lawful investor route. No Pages deployment or authenticated GitLab mirror sync verified in this run.


### Final repository count reconciliation — 15 December 2026

A fresh post-commit fetch of all five ledgers corrected the earlier run-note baseline for the issuer register. Exact non-empty data-row counts (header excluded) are: issuer verification 113; historical listing evidence 50; security history 66; identity observations 82; company-history events 29. CSE notice cohort remains 217 entries. All five CSV files were re-fetched; header widths are respectively 16, 27, 14, 9 and 20 columns. The Diaruza records VFS-0112, HLE-0050 and SEC-0066 are present in their ledgers. Identity observations for VFS-0112 are present as a separate provisional observation. Do not infer that all issuer rows are fully verified.


### Dynachem Pharmaceuticals Exports — CSE notice serial 43 — 15 December 2026

- Inspected the live default-branch progress log and all relevant CSE issuer/security ledgers before selecting the next unfinished notice entry. The CSE notice register contains 217 rows; the next entry after Diaruza Exports is DYNACHEM PHARMACEUTICALS EXPORTS LTD, serial 43, scrip 14131.
- Official CSE Company Database page 580 identifies scrip 014131, exact issuer name, De-listed status, paid-up capital Rs.115,785,000 and listing date 1997-02-26. The CSE notice dated 23-Mar-2023 includes serial 43/scrip 14131.
- Primary SEBI Adjudication Order ORDER/SS/SK/2019-20/4989 dated 17-Oct-2019 identifies Dynachem Pharmaceuticals (Exports) Ltd. It records 11 pending SCORES complaints (four older than six months); paragraph 5 states the issuer had been listed on DSE, was placed on the BSE Dissemination Board, and MCA showed it as Unlisted at the time. SEBI's order states DSE had been allowed to exit stock-exchange business by SEBI order dated 23-Jan-2017. Paragraphs 10-13 impose a monetary penalty of Rs.1,00,000 under section 15C. This is historical enforcement evidence, not proof of current status or an individual investor claim.
- DSE's official 04-Jan-2013 directory lists DYNACHEM PHARMACEUTICALS LTD, code 7668; DSE's official 29-Oct-2012 suspension list records the same code/name suspended from 04-Mar-2002. Because the DSE name omits '(Exports)', code 7668 is retained as a provisional name-variant crosswalk and is not merged with CSE scrip 14131 without issuer/CIN/depository evidence.
- Added VFS-0113, HLE-0051, SEC-0067 and a separate identity-observation row. No CIN, ISIN, security class, successor, current RTA or present investor route was promoted from secondary sources. Secondary CIN U24231GJ1992PLC018677 remains unverified.
- Updated ledgers: issuer verification, historical listing evidence, issuer security history, issuer identity evidence. No company-history event was added because a regulatory enforcement order is not a merger/name-change/security corporate-action event in the current event schema.
- Next verification: retrieve current MCA master/certified CIN history; obtain SEBI's 23-Jan-2017 DSE exit order and BSE dissemination-board record; prove or reject the DSE code 7668 crosswalk; obtain ISIN/security-class and RTA/depository evidence.
- Data coverage after this run (header excluded): issuer verification 114; historical listing evidence 51; security history 67; identity observations 83; company-history events 29; CSE notice cohort 217. These are record counts, not fully verified issuer-history counts.
- Final CSV field-width and duplicate-key checks and re-fetch of each edited file are required before treating this run as validated.


### Final post-cleanup validation — Dynachem research — 15 December 2026

- The issuer-verification CSV contained a quoted empty record (a one-field empty row), not merely a blank physical line. Removed that empty record and reserialized the CSV with all fields quoted. The identity-observation CSV's blank separator was also removed.
- Final validation is based on a fresh GitHub fetch of all five core ledgers and the CSE cohort. Expected and verified data-row counts: issuer verification 114; historical listing evidence 51; security history 67; identity observations 83; company-history events 29; CSE notice cohort 217. Header widths: 16, 27, 14, 9, 20 and 12 respectively. All records have matching field counts; dedicated IDs in issuer/listing/security/event ledgers are unique; VFS-0113 joins to HLE-0051, SEC-0067 and its identity observation. Identity observations intentionally repeat VARTA IDs because they are source observations, not one-row-per-issuer keys.
- GitHub Actions for the final progress commit c67009a86d1d65f6d1eba4b6d86cd7f7183d0303 returned VARTA site checks run 49417895442 (queued) and GitHub-to-GitLab mirror run 49417895460 (pending). No successful deployment or mirror sync is claimed.
- Release acceptance remains open: the five end-to-end feature journeys, privacy-first browser-local OCR, mobile/evidence usability and deployed-site verification have not been accepted. Record counts are not issuer-history verification percentages.


### Final count correction — 15 December 2026

The issuer-verification file contained one quoted empty record. After removing it, the correct live issuer data-row count is **113**, not 114. The other live counts are: historical listing evidence 51; security history 67; identity observations 83; company-history events 29; CSE notice cohort 217. VFS-0113 remains present and joins to HLE-0051, SEC-0067 and its identity observation. This correction supersedes the preliminary 114 issuer-row figure above.

### Eggro Paper Moulds — CSE notice serial 44 — 15 December 2026

- Inspected the live default-branch progress log and current issuer, listing, security, identity and company-event ledgers before selecting the next unfinished CSE notice entry. The official CSE 217-company register contains serial 44: EGGRO PAPER MOULDS LTD, scrip 15030.
- CSE company database page 580 reports EGGRO PAPER MOULDS LTD, scrip 015030, listing date 04-Jul-1995, paid-up capital Rs.38,025,000 and status De-listed. The 23-Mar-2023 Rule 21(2)(b) notice includes serial 44/scrip 15030.
- Primary MCA-hosted 1984 company-registration list (PDF page 123, row 7735) records exact company name EGGRO PAPER MOULDS LTD, CIN U21012UP1984PLC006664 and registration date 07-Aug-1984. Exact-name agreement with CSE supports a strong legal-identity match; direct original issuer application/CIN-to-security bridge and current MCA master remain outstanding.
- Secondary Moneycontrol pages associate the name with BSE code 530717 and ISIN INE093F01016, but also state it is not currently listed on BSE/NSE. No primary BSE or SEBI/NSDL/CDSL issuer-security crosswalk was located in this run. These identifiers are not entered as verified security continuity.
- Secondary MCA-derived profiles report paid-up capital Rs.37,778,000, last balance sheet 31-Mar-2005, and status “under process of striking off.” CSE reports historical paid-up capital Rs.38,025,000. This discrepancy and current legal status require primary MCA master, filed capital history, STK-7/Gazette or court/NCLT evidence; no final dissolution is inferred.
- Added VFS-0114, HLE-0052, SEC-0068 and one separate MCA/CSE identity observation. No speculative corporate-history event was added.
- Sources: https://www.mca.gov.in/Ministry/pdf/llpreg_1984.pdf#page=123 ; https://www.cse-india.com/listi/database/580 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 ; secondary leads https://www.moneycontrol.com/company-facts/eggropapermoulds/listing/EPM and https://www.zaubacorp.com/EGGRO-PAPER-MOULDS-LTD-U21012UP1984PLC006664.
- Next verification: current MCA status and any strike-off order; original CSE admission/delisting record; primary BSE/depository verification or rejection of BSE code 530717 and ISIN INE093F01016; security class/face value; RTA and lawful investor route.
- Baseline live row counts inspected before addition: issuer verification 113; historical listing evidence 51; security history 67; identity observations 83; company-history events 29; CSE notice cohort 217. Expected after addition: 114, 52, 68, 84, 29 and 217 respectively. These are data-entry counts, not fully verified issuer-history counts.
- Product acceptance, privacy-first OCR, mobile testing and deployment verification remain open; no release milestone is claimed complete.

## Automation research update — 2026-12-15 (CSE notice serial 45: EIDER INFOTECH LTD)

- Re-inspected live default-branch progress log and registers before edits. Official CSE notice confirms Eider Infotech is serial 45, scrip 15205; next entry is Elegant Pharmaceuticals, serial 46, scrip 15210.
- CSE Company Database page 590 records EIDER INFOTECH LTD, scrip 015205, listing 1997-02-26, paid-up capital Rs.199,900,000 and De-listed status. The 23-Mar-2023 notice confirms serial 45/scrip 15205.
- MSEI Circular 3605/2015 dated 02-Dec-2015 refers to SEBI order WTM/PS/96/CFD/DEC/2015 dated 01-Dec-2015, confirms MPS directions against Eider Infotech and describes it as earlier known as Eider Telecom. This does not prove security equivalence with CSE scrip 15205.
- MCA-hosted Chandigarh list dated 18-Sep-2017 records CIN L72200CH1990PLC010436; secondary profiles report U72200CH1990PLC010436. Preserve L/U conflict; current MCA master/certified history not retrieved. No CAPTCHA bypass attempted.
- Added VFS-0115, HLE-0053, SEC-0069 and one identity observation. No history event added because original name-change filing and security continuity remain unverified. No investor-wise data accessed.
- Sources: https://www.cse-india.com/listi/database/590 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 ; https://www.msei.in/SX-Content/Circulars/2015/December/Circular-3605.pdf#page=1 ; https://www.mca.gov.in/Ministry/pdf/DisqualifiedDirectorsChandigarhSearchable18092017.pdf#page=1 . Secondary CIN leads: https://www.tofler.in/eider-infotech-limited/company/U72200CH1990PLC010436 and https://www.zaubacorp.com/EIDER-INFOTECH-LIMITED-U72200CH1990PLC010436.
- Next verification: current MCA master/name history; original SEBI order; primary depository ISIN/security bridge; current RTA/investor route. Next issuer: ELEGANT PHARMACEUTICALS LTD, serial 46, scrip 15210.
- Product acceptance, local OCR/privacy, mobile QA and release deployment remain open. This issuer is not marked fully verified.


## 15 December 2026 — Radico Khaitan three-company restructuring case

- Added `radico-khaitan-three-company-restructuring-case.md` as a separate issuer-level historical case dossier. It is intentionally not inserted into the SEBI 70-company starter cohort or the CSE 217-company delisting cohort; no issuer-register IDs or CSV row counts were changed.
- Reconciled the 1997 shareholder allocation stated in the original Radico annual report: 62 residual Radico, 16 Maheshwari Drinks (fertiliser) and 22 Swaran Dhara Oil Mills (soya) shares for each 100 original shares.
- Verified the residual Radico 1:1 reverse-merger route into Abhishek Cements / renamed Radico and the later 5:1 ₹10-to-₹2 subdivision.
- Verified the Maheshwari Drinks → Rampur Fertilizers identity from the issuer website; FY2024–25 annual report confirms CIN, ISIN, CSE/MSEI listing, MAS RTA, ₹10 face value, and the public/physical-shareholder distribution. Its auditor stated no amounts were required to be transferred to IEPF for FY2024–25.
- Retrieved the official KCFL 2000–01 annual report: Khaitan Soya amalgamation order 08-Feb-2001, effective 01-Apr-1999, ROC filing 14-Feb-2001, 4 KCFL ₹10 shares for every 11 Khaitan Soya ₹10 shares, and 1,835,756 shares issued. KCFL's 2011 ₹10-to-₹1 split produces an illustrative 80 KCFL shares per 100 original Radico shares through the 22-share soya allocation.
- FY2025–26 KCFL annual report reports 3,385,299 shares held by IEPF Authority at 31-Mar-2026 (company-wide). Radico FY2025–26 report confirms IEPF transfers and current KFin contact; 4,650 shares in Radico's suspense escrow account are separately identified and not treated as IEPF holdings.
- Critical unresolved point preserved: two secondary-data CIN candidates appear under the Khaitan Soya name. The exact CIN of the 2001 merger party and the certified Swaran Dhara → Khaitan Soya ROC bridge remain unverified; no automatic identity merge was made. Individual folio/allotment, certificate-exchange and IEPF status remain registrar/IEPFA checks.
- No investor-wise or restricted personal data accessed. No claim of individual entitlement or guaranteed recovery made. No CSV ledger rows changed.
- Sources and detailed limitations are recorded in the case dossier. Deployment/Actions status was not part of this research unit and is not claimed.


## 15 December 2026 — Radico restructuring entity match audit

- Rechecked the BSE-hosted Radico 55th Annual Report (1997), which explicitly states that each 100 original shares would receive 62 residual Radico shares, 16 fertiliser-company shares and 22 agro-company shares. This is a direct shareholder allotment statement, not a balance-sheet ratio inference. The report records shareholder approvals dated 17-Jan-1998 and makes the scheme subject to financial-institution/creditor/High Court process.
- Cross-checked the Radico official reproduced BIFR scheme: the three-way restructuring effective 01-Jan-1997, transferee names Maheshwari Drinks and Swaran Dhara Oil Mills, and High Court approval dated 27-Nov-1998.
- Retrieved KCFL official product-history page and 2001–02 annual report. The former identifies Khaitan Soya as the Ratlam soya division spin-off and says it merged into KCFL in Feb-2001; the latter contains a notice asking erstwhile Khaitan Soya certificate holders to exchange certificates for KCFL shares.
- Rechecked KCFL 2000–01 annual report: 4 KCFL ₹10 shares for each 11 fully paid Khaitan Soya ₹10 shares; 1,835,756 KCFL shares issued; High Court order 08-Feb-2001; appointed date 01-Apr-1999; ROC filing 14-Feb-2001.
- Contemporaneous Economic Times shareholder correspondence (28-Apr-2002) calls Khaitan Soya formerly Swaran Dhara OTI Mills and reports a final exchange notice dated 05-Feb-2002. Treated as corroboration, not a primary order.
- CIN match remains deliberately unresolved: secondary data shows U99999UP1991PLC013892 with former name SWARN DHARA OIL MILL LIMITED and current name KHAITAN SOYA LIMITED, plus a separate U15140MP1999PLC013839 Khaitan Soya Limited at the same Ratlam location and reported amalgamated status. KCFL's public annual report does not identify the transferor CIN. No automatic merge and no CIN asserted as final.
- Updated the Radico case dossier with the new evidence hierarchy, revised pathway match statuses and remaining certified-document requirements. No personal/holder-level data accessed; no CSV counts changed.
- Commit: `f8eac01d5282a7a7185f4d33163a23de31fdc82b`. Dossier re-fetch validation pending at log-entry time.


## 15 December 2026 — Investor Entitlement Reconstruction worksheet

- Added `investor-entitlement-checker.html`, a browser-local case worksheet for original holdings, dated corporate-action branches, separate dividend record-date ledger, evidence gating, gap list, CSV export and print/PDF.
- Added a link from `forgotten-shareholders-platform.html` and a detailed end-to-end case-engine specification to the product blueprint.
- The worksheet does not transmit or save user inputs to VARTA. It explicitly prohibits PAN/Aadhaar, bank data, credentials, OTPs, full folios, DP/client IDs, signatures and unredacted certificate images.
- Calculation is intentionally conditional: only user-marked primary-source-reviewed rows with affirmative record-date eligibility are applied. Pending, conflicting and unknown rows are excluded/flagged. Dividend totals include only rows explicitly confirmed unpaid with a source; IEPF, paid, unknown and disputed amounts remain separately labelled.
- Official process references incorporated: MCA IEPF forms / IEPF-5 claimant FAQ; SEBI January 2026 Investor Service FAQ; SEBI circular dated 30-Jan-2026 removing Letter of Confirmation for covered service requests and providing direct demat credit after issuer/RTA due diligence (effective 2-Apr-2026).
- **Not complete at national automatic-engine level:** issuer/security identity, historical corporate actions and dividend disclosures are not yet comprehensive; no live access to personal issuer/RTA/depository/IEPF records exists. The worksheet is a first usable private reconstruction interface, not a guarantee or final determination. National data ingestion, event graph, test coverage, private verification workflow and deployment validation remain required.

## 2026-12-15 — Automation research run 9: Elegant Pharmaceuticals (CSE notice serial 46)

- Inspected the current default-branch progress log and all five research ledgers before editing. Pre-change data rows (excluding headers): issuer verification 115; historical listing evidence 53; security history 69; identity observations 85; company history events 29; CSE notice cohort 217.
- Primary CSE database page 590 identifies ELEGANT PHARMACEUTICALS LTD, scrip 015210, listing date 1993-05-28, paid-up capital Rs.44,000,000 and status De-listed. The CSE 23-Mar-2023 Rule 21(2)(b) notice lists it at serial 46.
- SEBI's official ISIN directory independently returns exact-name ELEGANT PHARMACEUTICALS LTD, equity fully paid, ISIN INE545401015, status Active. This is a separate identifier observation; no primary issuer-security crosswalk proves it is CSE scrip 15210.
- SEBI recovery records: Notice of Demand RC 4383/2021 dated 17-Dec-2021 names Elegant Pharmaceuticals Ltd; General Remittance Order dated 22-Dec-2022 gives CIN L24239MH1990PLC057214. A secondary MCA-derived profile spells the CIN-bearing company ELEGENT PHARMACEUTICALS LIMITED. This spelling/CIN mismatch is material. Do not join this CIN-bearing respondent to the CSE issuer based on similar spelling or the recovery title alone. The underlying recovery documents and MCA master/name history must be inspected.
- Added VFS-0116, HLE-0054, SEC-0070 and one identity observation. No company-history event, CIN assignment, BSE code, merger or RTA was invented. Current legal status and investor route remain unresolved.
- Source URLs: https://www.cse-india.com/listi/database/590; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2; https://www.sebi.gov.in/isin/isin_e.html; https://www.sebi.gov.in/enforcement/recovery-proceedings/dec-2021/notice-of-demand-rc-4383-of-2021-against-elegant-pharmaceuticals-ltd-_54661.html; https://www.sebi.gov.in/enforcement/recovery-proceedings/dec-2022/general-remittance-order-dated-22-12-2022-under-recovery-certificate-no-4383-of-2021-against-elegant-pharmaceuticals-ltd-cin-l24239mh1990plc057214-in-the-matter-of-failure-to-redress-investor-gri-_66487.html; https://www.zaubacorp.com/ELEGENT-PHARMACEUTICALS-LIMITED-L24239MH1990PLC057214 . Retrieved/reviewed 2026-12-15. CSE and SEBI are primary; commercial company profile is secondary lead only.
- Next actions: obtain MCA master and name history for exact CSE spelling; inspect SEBI recovery certificate/respondent identity; verify INE545401015 against BSE/NSDL/CDSL issuer-security masters; establish RTA and lawful investor route.
- Post-change target counts: issuer verification 116; historical listing evidence 54; security history 70; identity observations 86; company history events 29; CSE notice cohort 217. Counts are register coverage, not fully verified issuer histories.
- Validation required before acceptance: header/row widths, unique VFS/HLE/SEC keys, issuer joins, exact count and GitHub re-fetch of every edited file. No deployment or GitLab mirror success may be claimed without returned workflow evidence.
- Release gates remain open: five end-to-end feature acceptance journeys; browser-local/redaction-first OCR privacy tests; mobile tests; evidence UX; GitHub Pages and mirror verification. Targets remain 20–23-Dec-2026 for expanded usable release and 10–24-Jan-2027 for substantial verified release; these are targets, not completion assertions.


## 15 December 2026 — Automation run 10: product-first MVP QA and OCR privacy gate

- Inspected the current default-branch README, product landing page, five feature pages, progress log, MVP acceptance matrix, six core research CSVs, sitemap, browser test script and recent GitHub commits/workflows before editing.
- Refreshed live CSV row counts directly from GitHub: issuer verification 116; historical listing evidence 54; security history 70; identity observations 86; company history events 29; CSE notice cohort 217. Separate starter workqueues remain 70 issuer names, 140 IEPF-2/IEPF-4 issuer/form rows and 350 annual-report issuer-period rows; the latest documented annual-report audit is 10 reviewed / 340 pending. Register rows are not completed issuer histories.
- Confirmed the previous site-check run 49453135020 succeeded for commit 07c1a983b0b208035985a07a28b9caec2fa704c8. Its job logs show Python compilation, 16 unit tests passing, site HTML/local-link validation across 169 HTML files, and 91 Chromium page/viewport checks across 29 pages at 360px, 390px and 768px. The site checker reported eight sitemap coverage warnings at that commit.
- A follow-up commit 9c6058930f1a445fa56c3b83896d1ba8218d871a added the eight missing shareholder-tool URLs to sitemap.xml. A synthetic-image OCR privacy test was then added in commit e6399b07f6cbfa4a6c4a3bc8ca0de7ffe85440d5 and strengthened with a unique synthetic text sentinel in commit ad6afb11e0ca8e6e61765805e313f46ebaa9ca7d. The test creates an in-memory synthetic image, runs actual OCR in Chromium, checks extracted sentinel text, and asserts no non-GET/HEAD requests, no request bodies, and no sentinel in request URLs. This is a test design now committed; it is not yet counted as passed.
- At time of inspection, site-check run 49453399401 for ad6afb11... was in progress, Pages deployment run 49453398544 was queued, and GitLab mirror run 49453399613 had completed successfully. The prior site-check run 49453381439 was cancelled after a newer commit superseded it. No deployment is claimed for the latest commit.
- Updated this acceptance matrix with the 91-check result, expanded journey coverage, sitemap warning and pending synthetic OCR privacy test. No new issuer records were added in this product-first run; no research row counts were inflated.
- Remaining blockers: wait for the current synthetic OCR/privacy browser test and site-check; verify the Pages deployment after the latest commit; confirm the sitemap warnings are cleared; perform an independent browser-network review (the automated assertion covers browser-observed requests but does not inspect all browser internals); complete manual keyboard/accessibility and branch acceptance. The OCR engine script is loaded from a public CDN, while the selected certificate image is passed to in-browser Tesseract; CDN delivery is a third-party code dependency and must remain disclosed/subject to supply-chain review.
- MVP status: deployed MVP preview only, not accepted. All five feature pages exist; automated workflow coverage has expanded substantially, but the latest OCR privacy test and deployment are not yet passed.
- Next work: inspect current run results; if OCR test passes, record it and rerun site checks after any corrections. Then verify live Pages deployment, complete manual route/accessibility checks, and continue the CSE issuer queue separately.

## 15 December 2026 — Automation run 10B: Elite Appliances CSE lead

- Continued issuer research in parallel with product QA. The official CSE database page 610 records ELITE APPLIANCES LTD, scrip 015052, listing date 1997-02-26, paid-up capital Rs.30,356,000 and exchange status De-listed. The official 23-Mar-2023 CSE Rule 21(2)(b) notice lists the same name/code at serial 47.
- Added VFS-0117, HLE-0055, SEC-0071 and a separate CSE identity observation. No CIN, ISIN, face value, successor, merger, current legal status or RTA was inferred. CSE delisted status is not treated as dissolution or extinguishment of rights.
- Primary sources: https://www.cse-india.com/listi/database/610 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 . Retrieved 2026-12-15.
- Refreshed final register counts after the addition: issuer verification 117; historical listing evidence 55; security history 71; identity observations 87; company history events 29; CSE notice cohort 217. Separate queues: IEPF 140 rows; annual reports 350 rows (10 reviewed, 340 pending per latest recorded review).
- This is CSE exchange-history coverage only, not a fully verified issuer history. Next: obtain MCA master/CIN history, original CSE admission/exit records, depository/SEBI/BSE security crosswalk and current investor route.
- Product QA in same run: latest completed Chromium workflow 49453135020 passed 91 checks across 29 pages and three viewport widths; 16 Python unit tests passed. A synthetic-image OCR test was added in e6399b07f6cbfa4a6c4a3bc8ca0de7ffe85440d5 and strengthened in ad6afb11e0ca8e6e61765805e313f46ebaa9ca7d, but its latest site-check was superseded/cancelled before completion. GitLab mirror for ad6afb11... returned success. Latest commit's Pages deployment/site-check remains queued/in progress.
- MVP remains a deployed preview, not accepted. Browser-local OCR request test, manual accessibility/keyboard review, remaining branch acceptance and latest deployment verification are open. Tesseract.js is loaded from a public CDN; this dependency must be disclosed and reviewed even though the synthetic test is designed to ensure the certificate image/text is not transmitted.


## 15 December 2026 — Automation run 10C: Epic Enzymes and G P Industries

- Added **EPIC ENZYMES PHARMACEUTICAL And INDST. CHEM. LTD**, CSE notice serial 48, scrip 015058. The official CSE database records listing date 1997-02-26, paid-up capital Rs.85,878,990 and De-listed status. Added VFS-0118, HLE-0056, SEC-0072 and a separate identity observation. No CIN, ISIN, successor or current investor route was inferred.
- Added **G P INDUSTRIES LTD**, CSE notice serial 49, scrip 017073. The official CSE database records listing date 1994-03-30, paid-up capital Rs.73,090,000 and De-listed status. Added VFS-0119, HLE-0057, SEC-0073 and a separate identity observation.
- Important unresolved security conflict: SEBI's official ISIN directory lists G.P. INDUSTRIES LIMITED with active candidate ISIN INE088101014, while NSDL's June 2019 demat-admission publication associates that same ISIN with Honnavar Port Private Limited (row 234). Added SEC-0074 as an explicitly unlinked candidate/conflict. Do not connect this ISIN to CSE scrip 017073 until original ISIN allocation/cancellation and NSDL/CDSL issuer-master evidence resolves the discrepancy.
- Primary source links: CSE database pages https://www.cse-india.com/listi/database/630 and https://www.cse-india.com/listi/database/690 ; CSE 217-company notice https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 ; SEBI ISIN directory https://www.sebi.gov.in/isin/isin_g.html ; NSDL June 2019 publication https://nsdl.co.in/downloadables/NSDL-Updates/NSDL%20Update%20-%20June%2019.pdf#page=5 . Retrieved 15-Dec-2026.
- Re-fetched all four affected registers. Latest row counts: issuer verification 119; historical listing evidence 57; security history 74; identity observations 89; company history events 29; CSE notice cohort 217. The 70-company starter cohort remains separate from the CSE 217-name cohort. Register rows are evidence observations, not verified legal identities or completed issuer histories.
- Product QA: synthetic-image OCR test passed in Chromium. The test recovered the unique 928314 sentinel and observed only GET/HEAD requests, no request bodies and no sentinel in request URLs. Site-check run 49453872766 passed 16 Python unit tests, 169 HTML/local-link checks, zero SEO warnings, 87 responsive checks across 29 pages and nine functional recovery journeys. This automated test does not replace independent manual network review or reset/close cleanup verification.
- Current latest data/public-page commits require a fresh site-check and Pages deployment. GitLab mirror 49453872668 succeeded for the earlier 90bb revision; mirror for the latest data additions is pending.
- Annual-report queue remains 350 periods (10 reviewed, 340 pending); IEPF workqueue remains 140 issuer/form rows with no issuer-specific MCA filing history verified in that queue. Restricted investor-wise IEPF/MCA data remain inaccessible and are not copied.
- MVP remains a deployed preview, not accepted. Remaining release gates: latest site-check/Pages deployment, independent OCR network and cleanup review, keyboard/accessibility, full manual mobile workflows, and complete search/export/error-state acceptance.

## 15 December 2026 — Automation run 10D: Ganesh Foundry & Castings (CSE serial 50)

- Added VFS-0120 for GANESH FOUNDRY And CASTINGS LTD, CSE notice serial 50, CSE scrip 017075. The official CSE database records listing date 26-Feb-1997, paid-up capital Rs.44,020,000 and De-listed status.
- An issuer BSE filing dated 30-May-2018 identifies Ganesh Foundry & Castings Limited, CIN L27106BR1988PLC003002 and BSE scrip 513448. Issuer FY2019-20 annual return states the company was listed and identifies ABS Consultants Pvt Ltd as RTA for that year only.
- Issuer FY2021-22 annual report states BSE trading was suspended from 08-Dec-1997. It describes management's compulsory-delisting application, a SEBI show-cause notice in 2020, a stated SEBI receipt dated 29-Mar-2022, and an undertaking/offer proposal involving fair valuation and promoter/PAC acquisition. This is the company's account at that time, not proof that an exit offer was completed or paid.
- A 12-Jul-2022 secondary reproduction of BSE's 37-company notice lists Ganesh Foundry & Casting Ltd, scrip 513448, for delisting w.e.f. 13-Jul-2022. The original BSE circular/order and final fair-value/exit-offer documents are still required.
- CIN prefix conflict: the 2018 BSE filing and FY2019-20 annual return use L27106BR1988PLC003002; later FY2023-24 issuer-report material includes U27106BR1988PLC003002 in the header while other sections continue to display the L-prefix. No current MCA master was retrieved; do not claim the current CIN prefix or company legal status.
- Secondary market-data source suggests candidate ISIN INE449U01019 for BSE 513448. No primary NSDL/CDSL/issuer allocation record was obtained; stored separately as an unlinked lead, not a verified ISIN or bridge to CSE scrip 017075.
- Historical RTA lead: FY2019-20 annual return names ABS Consultants Private Limited. This is not verified as current RTA and is not prefilled as a verified contact.
- Primary sources: CSE database https://www.cse-india.com/listi/database/710 ; CSE 217-company notice https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 ; issuer BSE filing https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/30052018/fb8e115a-5f95-46e4-b105-978bcadb9e6e.pdf ; issuer FY2019-20 annual report https://ganeshsuper.com/wp-content/uploads/2022/01/GFCL-Annual-Report-19-20.pdf ; issuer FY2021-22 annual report https://ganeshsuper.com/wp-content/uploads/2025/06/GFCL-Annual-Report-21-22.pdf ; issuer FY2023-24 annual report https://ganeshsuper.com/wp-content/uploads/2025/06/GFCL-Annual-Report_23-24.pdf . Secondary leads: https://www.angelone.in/announcements/market/delisting-of-37-companies-by-bse ; https://www.moneycontrol.com/company-facts/ganeshfoundrycastings/listing/GFC02 .
- Latest register counts after addition: 120 issuer-verification rows, 59 historical-listing evidence rows, 77 security-history rows, 90 identity observations, 31 company-history events and a 217-name CSE notice cohort. These are research records, not fully verified issuer histories.
- Next checks: obtain original BSE delisting circular/order and public exit-offer/fair-value outcome; reconcile CIN prefix and legal status from MCA; verify ISIN and current RTA from NSDL/CDSL/issuer primary records; continue with CSE serial 51, Gemini Agritech Ltd.
- MVP remains a deployed preview, not accepted; product QA and manual release gates continue separately.


## 15 December 2026 — CSE notice serial 51: Gemini Agritech Ltd

- Added VFS-0121 GEMINI AGRITECH LTD as an additional CSE research lead outside the original 70-company SEBI 1999 cohort.
- Primary CSE company database page 710 records scrip 017178, listing date 1997-02-26, paid-up capital Rs.48,745,000 and status De-listed.
- CSE's listed-company profile page 720 separately records scrip 17178, CIN as NA, initial listing Feb 28 1997 and trading status SUSPENDED. These observations conflict with the database's De-listed label and differ by two days on listing date; both are retained without choosing one.
- CSE notice CSE/LD/15801/2023 dated 23-Mar-2023 lists Gemini Agritech at serial 51/code 17178 among 217 companies being delisted under Rule 21(2)(b). The notice is not an individual effective-date order and is not used to infer an exit date.
- Added issuer verification row VFS-0121, historical listing evidence HLE-0060, security-history record SEC-0078 and issuer identity evidence observation. No CIN, ISIN, other-exchange link, current RTA, current legal status or holder entitlement is asserted. No personal data was copied from CSE profile pages.
- Annual-report workqueue remains 350 rows; no annual report was reviewed in this identity-only update. IEPF issuer/form workqueue remains 140 rows; no original issuer-specific IEPF-2/IEPF-4 filing was verified.
- Source URLs: https://www.cse-india.com/listi/database/710 ; https://www.cse-india.com/listi/company/720 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=2 .
- Updated README coverage note to VFS-0121 and clarified that the expanded CSE lead set is separate from the original SEBI cohort. Counts are research rows, not verified legal histories.
- Next: continue serial 52 Gloria Chemicals Industries Ltd only after independent primary CSE profile/database retrieval; resolve identity and status conflicts before adding any claim route.


## 15 December 2026 — Automation run 11: product-first release-gate refresh

- Inspected the live default-branch README, forgotten-shareholders landing/platform pages, Old Shares Problem Solver, corporate-action calculator, certificate scanner, claim-assistance page, MVP acceptance matrix, progress log, data README, all six research/workqueue CSVs, workflow definitions, recent commits and current GitHub Actions runs before editing.
- Current default-branch head at inspection: `96de3166c156fafb109425a9150e936c0b463583`. The repository is public, writable by the connected GitHub app, and uses `main`.
- Refreshed exact CSV data rows from the live default branch: issuer verification 121; historical listing evidence 60; security history 78; identity observations 91; company history events 31; IEPF issuer/form index 140; annual-report issuer-period coverage 350; original SEBI 1999 starter cohort 70; CSE 2023 notice cohort 217. These are row counts, not completed issuer histories. Annual-report statuses remain 10 reviewed, 5 marked restricted/login-or-paid-access, and 335 not yet checked. Restricted means unavailable through the permitted public route; it is not a “not filed” conclusion.
- Inspected the scanner implementation. It accepts supported raster formats up to 15 MB, processes the selected File in the browser via Tesseract.js, warns users to redact sensitive fields, does not persist OCR text/image, and clears form state on reset/pagehide. The run-ID guard prevents stale OCR completion from repopulating the form after reset. The underlying convenience `Tesseract.recognize` operation is not explicitly cancelled on reset; active-worker termination/reset-under-load remains a manual test gap. The OCR library and language data are loaded from jsDelivr CDN, which remains a third-party code dependency and supply-chain/privacy disclosure.
- Current acceptance matrix already records the synthetic OCR test as passed: Chromium extracted the unique synthetic sentinel; browser request monitor observed only GET/HEAD requests, no request bodies and no sentinel in request URLs. This test is scoped to the exercised path, not every browser internal or CDN supply-chain behaviour.
- Latest GitHub Actions site-check run 49457789527 completed successfully for the current head. Job 152247054818 passed: 169 HTML files and local links validated; SEO audit reported zero warnings; 87 responsive page/viewport checks passed across 29 pages at 360, 390 and 768 px; nine functional recovery journeys passed. The workflow's Python compile/unit-test step also completed successfully; the acceptance matrix's prior recorded baseline is 16 Python tests.
- GitHub Pages deployment run 49457787492 completed successfully for the same commit; the build, report-build-status and deploy jobs all returned success. GitLab mirror run 49457789168 also completed successfully; the “Configure GitLab authentication” and “Mirror all branches and tags” steps succeeded. These results apply to the inspected SHA only.
- Attempted an independent web open of the deployed platform URL, but the web page fetch returned an internal accessibility error. Therefore deployment workflow success is verified, while independent live-page rendering could not be confirmed in this run.
- No issuer research rows were added in this product-first run. The research status snapshot is 121 issuer rows / 60 listing records / 78 security records / 91 identity observations / 31 company-history events; no aggregate “fully verified issuer” count is asserted because status strings are heterogeneous and several records intentionally preserve conflicting or provisional observations.
- Updated this acceptance matrix and progress log to replace stale run IDs/counts and record the successful OCR smoke test, site checks, Pages deploy and GitLab mirror. No restricted investor-wise data or personal certificate data was accessed or added.
- MVP decision: repository/deployed preview is available, but MVP is **not accepted**. Remaining gates include independent live-browser verification, manual reset/pagehide cleanup under active OCR, manual keyboard/accessibility review, full mobile workflow tests, and remaining IEPF/company-history search/filter/export/error-state plus broader corporate-action event acceptance.
- Next priority: run the active-OCR reset/cleanup test and independent live-browser/network review; then complete manual accessibility/branch acceptance. Continue CSE issuer research in a separate small batch (next register serial 52) only after primary-source matching is available.

- Final re-fetch QA detected three pre-existing malformed CSV rows (one historical-listing row missing its trailing `last_reviewed` field and two company-history rows missing their trailing `review_notes` field). Added only the missing trailing empty fields; no source claims or event values were changed. Re-fetched all eight checked CSVs: row widths now match headers in every record; unique VFS/HLE/SEC keys remain clean and there are zero orphan issuer references in listing/security registers.


## 15 December 2026 — Automation run 12: product-first OCR lifecycle repair

- Re-inspected the live README, progress log, MVP acceptance matrix, scanner page, scanner privacy tests, core research CSVs and recent GitHub commits/workflows before edits.
- Refreshed current live row counts: issuer verification 121; historical listing 60; security history 78; identity observations 91; company-history events 31; IEPF issuer/form 140; annual-report periods 350; SEBI 1999 starter cohort 70; CSE notice cohort 217. These are record counts, not fully verified legal histories. Annual-report status distribution was not recalculated in this unit.
- Repaired certificate-decoder.html: switched from Tesseract.recognize convenience API to a per-run worker, terminate worker after processing, explicitly terminate active worker on reset/pagehide, and terminate a worker created after a reset before activation. CDN library/language delivery remains disclosed as a third-party dependency.
- Added static regression assertions for worker creation, recognition, termination and reset/pagehide cancellation. This does not yet prove runtime cancellation-under-load.
- Commits: `636d41ac461520109facf2b6dc6fd353208ec380` scanner; `a825d2a64c1c67fd0be5747a0cfef8a5a4731330` regression test; `e432ffb10c126211269cd1756901d115b95459bb` acceptance matrix. This progress-log update is committed separately.
- Eight live CSVs were re-fetched and checked for consistent field counts: 121/16, 60/27, 78/14, 91/9, 31/20, 140/16, 350/12 and 70/9. CSE notice cohort remains 217. No CSV changed in this unit.
- Site-check workflow 49467006406 was pending and GitLab mirror workflow 49467006377 queued for the scanner implementation commit. Earlier successful runs for commit `da0edb8a...` do not prove the new code was built, deployed or mirrored.
- MVP remains a preview, not accepted. Outstanding gates: runtime OCR cancellation test, independent manual network review, keyboard/accessibility, full mobile journeys, IEPF/company-history search/filter/export/error acceptance, broader corporate-action event cases, and Pages verification after the latest code.
- No new issuer record added. Next research target remains CSE notice serial 52, Gloria Chemicals Industries Ltd, after primary CSE profile/database evidence is rechecked.
- No restricted investor-wise data, personal shareholder data, certificate images or secrets accessed or committed. No external AI service invoked.


- Follow-up after Run 12 commit: GitHub mirror run 49467006377 completed successfully for test commit `a825d2a64c1c67fd0be5747a0cfef8a5a4731330`. Site-check run 49467006406 was cancelled during dependency installation when newer commits superseded it; the run was explicitly re-queued via GitHub's retry action and is now queued. No pass is claimed until the retry finishes. The progress-log and matrix documentation commits are later than the test commit and are not covered by that mirror result.


## 15 December 2026 — Automation run 13: free active-OCR reset test

- Added a Playwright browser regression to the existing `tools/check_mobile_pages.py` suite. It creates a synthetic certificate image, uses the actual Tesseract.js worker, instruments worker lifecycle methods, waits for recognition to start, and clicks Clear this session.
- Assertions require real worker termination to settle, no termination error, empty file input and all session fields, disabled OCR button, reset status, and zero stale OCR textarea writes after queued continuations have had time to run.
- Added Python static regression assertions so the browser test cannot silently disappear from the CI suite.
- No paid browser service, wallet credits, personal documents or shareholder identifiers are used. The existing GitHub Actions site-check workflow installs Playwright and Chromium and will execute the test.
- Commits: browser test `15cde5cf15a84160f3fec3eec44ae723d5aa9d87`; Python guard `4d30c32a5f6de9fcc7e3e57da34fd60e143791a9`; acceptance matrix `c97ae796a94cb9e9a307fa3dbd442e56784146ff`.
- Runtime result is **pending** until the final post-documentation commit's GitHub Actions run completes. No pass is claimed yet. The test intentionally fails if it cannot observe a started recognition call, settled termination or a clean post-reset state.
- Next: inspect the final site-check run, correct any failure, then verify Pages deployment and GitLab mirror for the same final revision.


## 15 December 2026 — Old Shares Problem Solver linked to Company History Tracker

### Product change
- Connected the Old Shares Problem Solver to the existing public company-identity alias register. An exact historical/canonical alias can now resolve to the associated VARTA issuer record rather than requiring the user to know the notice-name spelling.
- Each matched issuer result now links directly to the Company History Tracker using its VARTA ID, opening the related company, alias, event and security-history context.
- The solver already loads issuer verification, identity evidence, security history, company-history events, historical listing evidence and the separate CSE notice cohort. The new link makes the tracker the deeper history view while the solver retains the case-specific route and official next-step guidance.
- Similar names are not automatically merged. Existing evidence-status, conflict and “what this source does not prove” limitations remain visible. No holder personal information is requested or transferred between pages.

### Files changed
- `old-shares-problem-solver.html`
- `tools/test_forgotten_shareholders_evidence.py`

### Commits
- Solver integration: `ebf77aad51cf51f56ff9bb2e0030ce52fbc923e6`
- Static regression test: `01342ccff7ede8e7527e691e2b71ae9a171f9933`

### Validation status
- Both changed files were re-fetched from the GitHub default branch after commit.
- A new regression test asserts that alias matching, company-history deep-linking, security/event evidence sources and the no-automatic-merge safeguard remain present.
- GitHub Actions site-check run `49469114423` for final commit `01342ccff7ede8e7527e691e2b71ae9a171f9933` was queued at this checkpoint. Browser/CI pass, Pages deployment and live-page verification are not yet claimed.
- This is an integration milestone, not full acceptance of the five-journey MVP. Full mobile workflows, search/error/export cases, evidence coverage and manual privacy/accessibility checks remain open.

### Next
1. Verify the new CI run and repair any failures.
2. Test exact historical alias, VARTA ID, unmatched name and ambiguous candidate cases in a real browser.
3. Confirm the tracker opens with the matching VARTA ID and renders associated aliases, events and security evidence.
4. Continue primary-source issuer identity and event research; never infer entitlement from issuer-level evidence.


## 15 December 2026 — National MCA company-master search expansion

### Product implementation
- Added `js/mca-company-master.js`, a reusable browser-side client for the official Ministry of Corporate Affairs RoC-wise Company Master Data resource on data.gov.in (resource ID `4dbe5667-7b6b-41d7-82af-211562424d9a`).
- Added a national exact-name or CIN/LLPIN lookup panel to Company History Tracker. Results show company identity/master fields and explicitly distinguish them from historic listing, ISIN continuity, IEPF, RTA, ownership and entitlement evidence.
- Added the same optional national exact-name check to Old Shares Problem Solver, so a company not found in the 70-name cohort can still be checked against the wider official company-master snapshot.
- Added hand-off links between national results and the Old Shares Problem Solver / Company History Tracker.
- API key is entered by the visitor, sent only to the official `api.data.gov.in` endpoint as required by the API, and is not written to localStorage/sessionStorage, sent to VARTA endpoints, or included in exports. No API key is embedded in source or repository.
- Search uses exact `CompanyName` or `CIN` filtering; no fuzzy/prefix capability is claimed. An API error or zero exact matches is not proof that a historical company never existed.

### Data vintage and limits
- Official OGD catalogue metadata showed an update date of 13-Oct-2026; the RoC-wise resource page states its underlying company data are up to 03-Nov-2023. This material vintage limitation is displayed in the tracker.
- The resource is a national legal-entity identity snapshot. It is not a complete historical company-name archive, share register, IEPF claimant database, security master, exchange listing history or corporate-action feed.
- Former-name research beyond VARTA's current cohorts still requires primary MCA name-change records, exchange notices, issuer disclosures, court/insolvency records and reliable security identifiers. No similar-name auto-merging is permitted.

### Files changed
- `js/mca-company-master.js` (new)
- `company-history-tracker.html`
- `old-shares-problem-solver.html`
- `tools/test_forgotten_shareholders_evidence.py`

### Validation status
- New static tests cover official resource ID/endpoint, exact CIN/name filters, absence of browser storage, national search UI on both pages, and safe no-match/API-error language.
- All four files were re-fetched from the GitHub default branch after commits.
- Site-check workflow for the current code/doc SHA is pending/queued at this checkpoint; no browser/API live test, Pages deployment, or national search success is claimed.
- The API key was not available to this run and was not requested in chat. Use the key locally in the password field on either VARTA page; never paste it into chat or commit it.

### Next
1. Verify CI and live Pages deployment for the final commit.
2. Run browser tests for exact CIN, exact legal name, no exact match, API error, key non-persistence and links between the two journeys.
3. If the user wants broad fuzzy search without a visitor-supplied key, add a server-side scheduled national snapshot importer using a private GitHub Actions secret; do not put the key in static client code.
4. Continue a separate historical issuer/security research pipeline; current national master data must not be described as full old-share coverage.


### Additional tracker integration repair — 15 December 2026
- Corrected the Company History Tracker so security-history rows render after the asynchronous CSV load completes (previously the table render could run before the data arrived).
- Corrected the `?issuer=VFS-…` deep link so it triggers the search render after pre-filling the VARTA ID.
- Added a regression test for both behaviours.
- Commits: `1d809eea03ba51379aff94ebf356fe895564e76e` (tracker fix), `a2acb54ef52fea17cc6d8747546a9e4ac38333eb` (test).
- CI for the final documentation/code head remains pending; no live browser pass claimed.


## 15 December 2026 — CSE 217 searchable index and five-journey release-gate review

### Work completed
- Added `js/cse-217-search.js` and integrated it into `company-history-tracker.html`.
- Users can now search the official CSE notice cohort by company-name substring, CSE scrip code or notice serial; results open the source notice and the full 217-row CSV is downloadable.
- The UI explicitly labels the 23-Mar-2023 CSE/LD/15801/2023 Rule 21(2)(b) notice as historical exchange evidence only. It does not imply current legal status, dissolution, exit price, successor identity, ownership or entitlement.
- Added static regression tests for 217 row count, unique serials/codes, date/reference, official source URLs, safe text rendering and load-error handling.
- Re-fetched changed files after GitHub writes.

### Research and evidence counts
- CSE notice cohort: 217 entries; 217 unique serials and 217 unique CSE scrip codes; one notice date (23-Mar-2023) and one reference (CSE/LD/15801/2023). These are notice entries, not completed issuer histories.
- SEBI 1999 starter cohort: 70 notice names.
- IEPF workqueue: 140 issuer/form rows (70 × IEPF-2/IEPF-4). CAT-3 restricted data remain inaccessible for public investor-wise extraction; no issuer is marked "not filed" solely because the restricted data are unavailable.
- Annual-report register remains issuer-period based; restricted/access-required rows are not counted as reviewed.
- No CSE issuer was promoted to verified legal/security lineage in this run. No new verified/provisional issuer-lineage count is claimed.

### Five-journey QA review
- IEPF database: issuer-level queue and public aggregate evidence exist; interactive public search/export/error/mobile acceptance remains open.
- Company history: SEBI 70 cohort, alias/event/security evidence, OGD national snapshot lookup, and CSE 217 notice search are present; deployed desktop/mobile acceptance remains open.
- Calculator: user-configurable HTTPS-source event ledger; pending/conflicting events excluded; "reviewer verified" is only a user attestation and VARTA does not authenticate the document. Scheme arithmetic is not personal entitlement. Edge-case browser tests remain open.
- Scanner: browser-local OCR and heuristic field hints; manual review required; no remote AI model; worker cleanup/reset safeguards exist. Current-head real browser OCR/network/mobile validation remains open.
- Claim roadmap: free-first issuer/RTA, DP, IEPF, transmission and related routes with explicit missing-evidence states. End-to-end mobile/accessibility validation remains open.
- MVP remains a repository-ready preview, not an accepted release: same-head five-journey functional/privacy tests, mobile checks and verified deployment are still missing.

### CI/deployment/mirror
- Site-check run 49469624766: cancelled; its HTML/links/mobile job was cancelled, not passed.
- Pages run 49469623118: build job succeeded; deploy and report-build-status jobs were cancelled. No live deployment is claimed.
- GitLab mirror run 49469624816: pending/no jobs returned; no mirror sync is claimed.
- New commits in this run: CSE search module `f7e1ef6ee8b808e9602717d65ccbed8b54db0e17`; tracker integration `76fe4bf275064a24d1794d6a66ed4636aba720df`; regression tests `455e37b212351b21aff7f018a025cdf4bffd4db1`; acceptance matrix `0f2c345da18417f4ba83529982784b1f2766649d`.
- The latest changes will trigger new workflows. Do not claim those pass until their exact final-head run is complete.

### Next
1. Wait for one final-head CI + Pages + mirror cycle; avoid rapid extra commits that cancel deployment.
2. Run browser tests for CSE name/code/serial/no-match/fetch failure and all five journeys on desktop and mobile.
3. Research CSE issuers in small primary-source batches. CSE notice proves the listed name/scrip entry and notice context only; CIN, security class, admission date, successor, ISIN and RTA require separate source evidence.


### CSE search coverage clarification and CSV repair — 15 December 2026
- Added the CSE 217 search module to Company History Tracker and updated the coverage statement to distinguish the 70-name SEBI cohort, separate 217-entry CSE notice, historical evidence registers and optional OGD company snapshot.
- Quote-aware structural validation of seven key CSV registers found a malformed pair of fields in `issuer-iepfevidence-register.csv`: two unquoted commas created 12-field data rows under an 11-column header. Corrected both verification-note fields; revalidation now reports 12 data rows × 11 columns with zero row-width errors.
- Also revalidated: CSE notice 217 × 12; IEPF workqueue 140 × 16; company history events 31 × 20; security history 78 × 14; issuer verification 121 × 16; issuer-year coverage 350 × 12. All row widths match headers.
- Duplicate VARTA IDs in the IEPF workqueue and annual-report register are expected because each issuer has multiple form/year rows; they are not treated as unique record IDs. CSE serials and scrip codes were separately checked unique.
- Added regression tests for CSE index row count/unique serials/codes, safe search rendering, tracker integration and IEPF CSV row width/record ID uniqueness.
- Commits: CSE module `f7e1ef6ee8b808e9602717d65ccbed8b54db0e17`; tracker integration `76fe4bf275064a24d1794d6a66ed4636aba720df`; CSE tests `455e37b212351b21aff7f018a025cdf4bffd4db1`; IEPF CSV repair `1ecd86ca431de5fa1824bff1ca391a9212e76c42`; CSV test `1c3ec73b352ad216451e93743ee64adc97241517`; coverage clarification `018122329b2643fceec691694dadf8cd1dc9e99a`; acceptance matrix `bdaaf21259a47993092f60f4e2296cc430288b7e`.
- No new issuer-level legal/security lineage was verified. CSE 217 notice rows remain exchange notice entries only.
- CI/Pages/mirror for the current head are queued/pending at this checkpoint; no browser pass, deployed release or mirror sync is claimed.


### CSE issuer-level lineage queue created — 15 December 2026
- Created `cse-217-issuer-research-queue.csv` with all 217 official CSE notice entries and unique internal research IDs (CSE217-001 through CSE217-217).
- Each row carries the notice serial, CSE scrip, exact name, 23-Mar-2023 date/reference, official CSE notice URL/page, and separate empty fields for candidate CIN, listing admission date, security class, successor, BSE/NSE code, ISIN, RTA and legal status.
- All rows are explicitly marked pending/no issuer-lineage review. No missing identifiers or successors were filled from name similarity or inferred.
- Added a download link in Company History Tracker and tests for 217 rows, unique IDs, official source URLs, pending status and empty unverified identifiers.
- Re-fetched queue, tracker, module and tests. Queue is 217 rows × 27 columns, zero row-width errors, 217 unique internal IDs.
- Commits: queue `d320ce10767d21f79fe6e9866de787c26f36b524`; tracker link `2c5383fa0ac3f7511253dec471eb8e7206a4f992`; tests `c221ded656cb470dc7f104290ceb73f87625f614`; matrix `b410c594d4a9fad38ad743442f686d8504f14ed0`.
- No CSE issuer-lineage status was upgraded to verified in this unit. This creates a parallel review workqueue; it does not complete the 217 issuer histories.


### CSE browser test added to responsive suite — 15 December 2026
- Extended `tools/check_mobile_pages.py` to exercise CSE search by exact company-name substring (XEDD TELECOM), scrip code (34001), no-match and clear/reset.
- The responsive page sweep already covers 360px, 390px and 768px widths; the functional CSE interaction is executed at desktop width after the viewport sweep. Mobile rendering is covered by the page sweep, while the CSE control interaction still needs a passing real-browser run.
- Added a unit regression assertion for the CSE browser cases.
- Commits: browser suite `34d8efe0e9d0fda6e7b3e249923019b99ac76ce8`; unit test `063cbcee271bd0a68fa7f548cccbcc4dd0d2886c`; matrix `282cde432470f6db1160c4431424bf6f9ecca38a`.
- No browser pass is claimed; CI must execute the final head.


## 15 December 2026 — Automation run 2: final-head QA and first CSE evidence batch

### Repository and release checks
- Re-inspected README, current progress log, MVP acceptance matrix, company tracker, mobile browser test, and current research registers on the default branch.
- Fixed the OGD workflow's Linux validation failure in commit 87f20398e71302f9020b09f721a7bc1279501247: the Ubuntu runner no longer tries to execute the Windows-only PowerShell helper; it checks the helper's presence and secure-key handling using Python.
- Site-check run 49474659413 completed successfully for commit 87f20398e71302f9020b09f721a7bc1279501247. Its browser job passed 87 responsive checks across 29 pages at 360, 390 and 768 px, nine functional recovery journeys, and an active-OCR reset test: the real worker was terminated and no stale OCR result repopulated cleared fields. Job log explicitly reported this PASS.
- GitHub Pages deployment run 49474658166 completed successfully (build, deploy and report-build-status jobs all succeeded) for the same commit.
- GitLab mirror run 49474659264 completed successfully; GitLab authentication and mirror-all-branches-and-tags steps succeeded for the same commit.
- OGD run 49471188745 failed before reading the configured secret or contacting OGD: its Validate importer step invoked 'powershell' on Ubuntu, which returned command-not-found. The fix is now committed, but a new manual workflow_dispatch is still required. No conclusion about API-key validity or 70-issuer import is available.

### CSE issuer research — batch 1
- Reviewed the first CSE cohort entry, A C E LABORATORIES LTD, notice serial 1, CSE code 11064.
- Primary CSE notice dated 23-Mar-2023 (CSE/LD/15801/2023) lists the company and code among the 217 Rule 21(2)(b) delisting entries: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf
- CSE's official company database entry for code 011064 records A C E LABORATORIES LTD, initial listing date 1993-10-19, and status De-listed: https://www.cse-india.com/listi/database
- Updated only the source-supported historical listing date and CSE exchange status in CSE217-001. CIN, security class, BSE/NSE code, ISIN, successor, RTA and legal entity continuity remain unresolved. Preserved source code formatting difference 11064/011064 rather than silently normalising it.
- Commit: f7e8fb649b9c19460d9d1c24de47b094fd454a5f. This is partial exchange-history evidence for one issuer, not a completed issuer lineage or personal entitlement finding.

### Counts and validation boundaries
- CSE notice cohort remains 217 entries; first CSE research row now has partial official exchange evidence, 216 remain untouched/pending. Fully verified complete issuer lineages added this run: 0.
- Annual-report workqueue remains 350 issuer-period rows; prior documented audit is 10 reviewed, 335 not checked, 5 access-restricted. This run did not inspect new annual reports.
- IEPF workqueue remains 140 issuer/form rows; no new issuer-specific filing verification. CAT-3 restricted investor-wise datasets remain inaccessible and unqueried. Absence of public evidence is not recorded as not filed.
- The current CSE queue re-fetch and structural validation is required after the row update; no private investor data was accessed or added.

### MVP decision
- Status: deployed MVP preview, not accepted. Current-head site-check, Pages deployment and GitLab mirror are confirmed. Automated responsive/functional smoke tests and active OCR reset test passed. Manual keyboard/accessibility and complete mobile interaction acceptance remain open; full five-journey search/filter/error/export branch matrix and independent live-site/network review remain open.
- Next: re-fetch and validate the updated CSE CSV; trigger a new OGD workflow run after the Linux fix; continue CSE issuer research in small source-backed batches without promoting unresolved CIN/security links.


## 15 December 2026 — release-gate confirmation on current main head

### Repository and CI evidence
- Audited the live default-branch README, Forgotten Shareholders research README, progress log, CSE 217-company queue and evidence/privacy test module.
- Current main head at audit: `04a2195b2c6241153f958f2082b6a9210af03c64` (CSE evidence-limit wording clarification).
- Site checks run `49480444575` completed successfully on this exact head. Job `152322338173`: Python maintenance-tool compilation, HTML/local-link checks and real-browser mobile/tablet tests all completed successfully.
- GitHub Pages deployment run `49480442434` completed successfully on this exact head; build, artifact upload and deploy jobs succeeded.
- GitLab mirror run `49480444533` completed successfully on this exact head; authentication and mirror steps succeeded.
- These are workflow confirmations, not an independent manual audit of every deployed journey or a guarantee of accessibility conformance.

### Research ledger
- CSE queue remains 217 notice-derived candidates. CSE217-001 (A C E LABORATORIES LTD) has partial official CSE database evidence: scrip formatting 011064, listing date 1993-10-19 and database status De-listed; the separate 2023 notice uses 11064. CIN, security class, successor, BSE/NSE code, ISIN and RTA remain unresolved. No complete verified lineage was added in this run.
- CSE217-002 through CSE217-217 remain pending in the queue; notice inclusion alone is not issuer/security lineage verification.
- Existing starter cohort remains 70 SEBI notice names; this is not national coverage.
- Prior documented research baselines remain 350 annual-report periods (10 reviewed, 340 outstanding) and 140 IEPF issuer/form checks (no issuer-specific original filing evidence captured in that register snapshot). These counts are carried forward from the last audited register entry and were not re-counted in this workflow-only verification.
- Restricted investor-wise IEPF/MCA information was not accessed. No holder-level personal data was added.

### Product status and release decision
- Repository preview on the audited head has successful automated site/mobile checks, Pages deployment and GitLab mirror.
- Do not label the product a fully accepted MVP yet: the automation evidence does not independently certify all five journeys' full end-to-end business rules, accessibility, privacy threat model or deployed-site manual verification. Continue with a focused manual five-journey reviewer gate and explicit limited-coverage notice.

### Next tasks
1. Run the OGD importer from an environment with lawful network access to api.data.gov.in; hosted-runner network access was previously blocked. Keep the API key in the user's local secure prompt/environment, never in chat or committed files.
2. Research CSE serials 2–5 only from exact-name primary evidence; do not create name-based merges.
3. Perform manual reviewer checks for calculator entitlement separation, scanner no-upload behaviour, roadmap route separation and IEPF empty/restricted states.
4. Re-count annual-report and IEPF workqueues from current CSVs before publishing new totals.


## 15 December 2026 — Automation run 4: current-head release audit and CSE issuer 2

### Product / repository
- Re-fetched the README, data README, current feature pages, CSE research queue and MVP acceptance matrix.
- On head `da8f71918f933f892e4463a54de2cf96c4adb9f5`, site checks run `49486371090` passed; job `152341967083` completed Python maintenance-tool compilation, HTML/local-link checks and real-browser mobile/tablet tests.
- Pages deployment run `49486368513` passed all build/upload/deploy jobs. GitLab mirror run `49486371056` completed successfully on the same head.
- Added a current-head release audit to `mvp-acceptance-matrix.md`, committed as `ed483d0dcb9bd011ce0fb903a3038c2d80f9354e`; fetched the exact commit's raw file and confirmed the audit text.
- Release remains a deployed preview. Manual five-journey business-branch acceptance, independent scanner network/supply-chain review, keyboard/accessibility review and independent live-browser inspection remain open.

### CSE serial 2 — A R M POLYMERS LTD
- Official CSE 2023 Rule 21(2)(b) notice records serial 2, scrip 11077 and exact name A R M POLYMERS LTD: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf
- Official CSE company page for scrip 11077 records the same exact name, initial listing date 07-Aug-1994, CIN NA, trading status SUSPENDED, listing-agreement compliance Non-compliant, paid-up capital 44055000 and registered office at 31 KM Stone, Sanand-Viramgam Highway, Iyava, Sanand, Gujarat: https://www.cse-india.com/listi/company
- Updated only source-supported CSE issuer observations in `cse-217-issuer-research-queue.csv`. Status is explicitly partial. CIN, security class, legal continuity, successor, BSE/NSE code, ISIN, RTA and investor route remain unresolved.
- Kept historical CSE trading suspension distinct from the later 2023 delisting notice. Neither establishes dissolution or personal entitlement.
- Commit: `df1b4706221bc3952cbad923c73b71d902586e00`. Re-fetched the exact commit's raw CSV and confirmed the updated row and evidence limitation.
- CSE queue now has 2 partial official exchange-history observations, 215 untouched/pending rows, and 0 complete verified issuer lineages.

### Research boundaries
- CSE notice population: 217; two partial CSE database matches; no complete issuer lineage claimed.
- SEBI starter cohort: 70; remains separate from CSE cohort and is not national coverage.
- Annual-report queue: 350 rows; latest audited baseline 10 reviewed, 5 access-restricted and 335 not yet checked; no new annual reports reviewed in this run.
- IEPF queue: 140 issuer/form rows; no new issuer-specific original filing evidence captured in this run. Restricted investor-wise MCA/IEPFA datasets were not accessed.
- These counts are evidence-ledger statuses, not counts of investors or entitlements.


## 15 December 2026 — CSE primary database batch and CI repair

- Reviewed official CSE company database entries for CSE217-003 ABNER PHARMACEUTICALS LTD (scrip 011160; listing 1987-05-02; database status De-listed), CSE217-004 AIRCOMMAND AIRTECHNICS LTD (011086; listing 1993-08-13; De-listed), and CSE217-005 ALEXCON EXTRUSIONS LTD (011186; listing 1991-12-27; De-listed). The CSE 2023 notice uses unpadded codes 11160, 11086 and 11186. Source: https://www.cse-india.com/listi/database and https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf.
- Recorded only exchange-database observations. CIN, security class, successor, BSE/NSE code, ISIN and RTA remain unresolved for all three. No complete verified issuer lineage added.
- Current CSE queue now has five partial official CSE database observations (serials 1–5); 212 entries remain without this additional database review. This is not a count of fully verified issuer lineages.
- CI run 49496416555 failed because CSE217-002's conflict note used “neither establishes” while a test required the literal “does not establish”. Corrected the wording in commit 754baa4d4c704ebd25c94c08abd28000bcbd5106 and re-fetched the file. No evidence fields were changed.
- Added CSE database observations for serials 3–5 in commit e715acac456afc19924630bdba1e5a333c0d54cb; re-fetched the CSV and confirmed the updated blob SHA. New site-check, Pages and mirror results must be checked against the latest main head before any release claim.
- Public CSE database labels are exchange-reported current database status; they do not establish company dissolution, shareholder entitlement or security continuity. Restricted investor-wise data remains inaccessible.


## 15 December 2026 — CSE serials 6–8 archival address evidence

- Re-fetched the official CSE 23-Mar-2023 Rule 21(2)(b) notice and the CSE-hosted archival Z-category list. The notice identifies ANAND COTSPIN LTD (scrip 11095, serial 6), ANKIT YARNS LTD (11096, serial 7) and ARIHANT THERMOWARE LTD (11274, serial 8). The separate CSE archival list repeats the exact names/codes and provides historical contact addresses for all three.
- Added only those historical address observations and the official CSE source URL to the three existing queue rows. The addresses are explicitly not represented as current addresses, and no listing date, CIN, security class, legal status, successor, ISIN or RTA was inferred.
- Research classification remains Pending — no issuer-lineage review yet. These are additional exchange-published archival observations, not completed identity matches or verified investor routes.
- Validation: three intended IDs matched exactly; no other queue row was changed. Full CSV width/unique-ID validation is not claimed by this connector write and remains part of repository CI.
- Sources: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf ; https://www.cse-india.com/upload/download/List%20of%20Z%20Category%20Companies%20to%20be%20delisted%20from%20CSE.html

### Product and release gates
- Latest inspected default-branch commit before this entry: 7cd84d494452e26ec702ae45cdd8741b42c8a8e4.
- The five product journeys remain an implementation inventory, not a newly completed end-to-end acceptance run. No MVP acceptance or new deployment success is claimed in this entry.
- Next: obtain official CSE database pages for serials 6–8 where exact entries can be independently located; then pursue MCA legal identity and original admission/security evidence. In parallel, run the latest site-check, Pages and mirror workflows against the resulting commit.

## 15 December 2026 — local MCA OGD 70-issuer lookup completed

- The local Windows helper `tools/run_ogd_company_master_windows.ps1` completed the 70-issuer candidate lookup against the MCA Company Master OGD resource.
- User-provided run output confirms 70/70 issuer queries processed and 0 API failures. The checkpoint was saved to `data/forgotten-shareholders/ogd-company-master-candidates.csv`.
- The uploaded CSV contains 70 rows: 1 exact-name candidate, 34 alias-variant candidates requiring manual legal-identity review, and 35 with no match across conservative name variants. There are 35 populated CIN candidates; no duplicate CIN appears in this 70-row result.
- The uploaded file's Git blob SHA matches the current repository file exactly; therefore no CSV replacement was necessary. The result is already present in the repository.
- Candidate name/CIN matches are not verified historical issuer/security lineages. OGD listing status is a current company-master field and does not establish historic exchange admission, delisting, ISIN continuity, IEPF filing, shareholder ownership or personal entitlement. No-match rows are not proof that an issuer never existed.
- Next: manually review the 35 CIN candidates against issuer-specific primary legal identity and exchange/security evidence; research the 35 no-match names through alternate primary sources without promoting fuzzy name matches; keep the annual-report and IEPF workqueues separate.

## 15 December 2026 — OGD candidate review batch 1 (VFS-0003 to VFS-0010)

- Reviewed primary government-hosted and issuer-originated evidence for five OGD candidates. Added two source records to `issuer-identity-evidence.csv` for VFS-0004 ALPS MOTOR FINANCE and VFS-0007 ANKUSH FINSTOCK.
- VFS-0004: the government-hosted provisional listed-company reconciliation (31-Mar-2021) lists ALPS MOTOR FINANCE LIMITED with CIN L65923DL1987PLC027305 as a BSE company; an issuer-originated BSE filing identifies scrip 538423. This supports historical company/security association. A BSE index release also records a trading suspension effective 26-Aug-2015; a 2024 delisting date surfaced only in secondary data and is not promoted to primary-verified status. ISIN and current RTA remain to be checked.
- VFS-0007: the government-hosted provisional listed-company reconciliation (31-Mar-2021) lists ANKUSH FINSTOCK LIMITED with CIN L65910GJ1993PLC019936 as a BSE company; an issuer-originated BSE filing dated 28-Jun-2016 identifies scrip 531519 and the same CIN. This supports historical company/security association. A final/operative delisting order, ISIN and current RTA remain outstanding.
- VFS-0003 ADVANCE BIO-COAL: SEBI and Lok Sabha sources corroborate the historic issuer name, but the OGD CIN L10102GJ1994PLC023901 and scrip 531271 are not established by the primary sources inspected. Kept them provisional.
- VFS-0006 AMIGO EXPORTS: official MCA/SEBI/Lok Sabha sources support historic issuer-name references; the OGD CIN candidate U18104TN1989PLC018350 is not independently corroborated by a primary MCA extract in this review. Kept CIN and security lineage unresolved.
- VFS-0010 AVR SECURITIES: secondary company-data pages show a possible name/CIN candidate U67120TZ1994PLC005500, but no primary MCA or exchange evidence was captured in this review. Kept unresolved.
- No entitlement, current ownership, IEPF transfer, or claim route was inferred. This batch added two evidence records; it did not mark any of the five candidates as a fully verified issuer lineage.

## 15 December 2026 — VFS-0011 Bhavna Steel Cast status-conflict review

- Reconciled the 2026 local OGD Company Master result for VFS-0011 (CIN L27109GJ1989PLC012346), which returns listing_status=Listed, with a separate 2018 MCA-derived public snapshot reproduced by Economic Times, which reports listing_status=Unlisted and last AGM 31-Dec-1992 / last balance sheet 31-Mar-1992.
- The two dated company-master observations conflict. Neither identifies an exchange, scrip, ISIN or operative admission/delisting order. The current exchange/security status is therefore left unresolved.
- The existing MCA 1989 registration-list evidence supports the exact legal name/CIN association. The existing 2000 Lok Sabha DCA not-traceable entry remains historical government context only; it is not treated as a current liquidation order or proof of holder entitlement.
- Updated only the VFS-0011 verification note and next-evidence requirement in issuer-verification-register.csv. No exchange status, ISIN, delisting date, IEPF transfer or entitlement was inferred.
- Sources reviewed: https://www.data.gov.in/catalog/company-master-data ; https://economictimes.indiatimes.com/company/bhavna-steel-cast-limited/L27109GJ1989PLC012346 ; https://www.mca.gov.in/Ministry/pdf/llpreg_1989.pdf .

## 15 December 2026 — VFS-0012 Charms Industries primary security-history verification

- Verified exact legal issuer identity and CIN L72900GJ1992PLC017494 through MCA's 1992 registration list and BSE issuer-originated filings.
- SEBI's October 2026 public announcement independently identifies Charms Industries Limited, CIN L72900GJ1992PLC017494, BSE scrip 531327, old ISIN INE442C01012 (marked suspended), new ISIN INE442C01020 and temporary ISIN IN8442C01029.
- The announcement records an NCLT Ahmedabad capital-reduction order dated 26-Mar-2026 reducing face value from ₹10 to ₹1; BSE listing approval dated 14-Aug-2026 for 4,106,100 shares of ₹1 face value; and says corporate action to NSDL/CDSL was still in process and trading was suspended for procedural reasons as of the announcement. This is a dated suspension/corporate-action transition, not delisting.
- Updated VFS-0012 issuer verification and added source-backed identity/security evidence. No personal shareholder data was copied from the public announcement. No individual demat credit, IEPF transfer, ownership or entitlement is inferred.
- Remaining checks: later BSE resumption notice, NSDL/CDSL corporate-action completion, current ISIN master, RTA confirmation and final open-offer status.
- Sources: https://www.sebi.gov.in/sebi_data/commondocs/oct-2026/Charms%20Industries%20Limited-pa_p.pdf ; https://www.bseindia.com/xml-data/corpfiling/AttachHis/5c040726-675d-47d7-8821-5d277a00e3b8.pdf ; https://www.bseindia.com/xml-data/corpfiling/AttachHis/6dc46f6e-b5a0-43f6-90da-dfc12843b8db.pdf ; https://www.mca.gov.in/Ministry/pdf/llpreg_1992.pdf .


## 15 December 2026 — CSE issuer records 9–11: official exchange status cross-check

### Research completed
Reviewed the next three records in the 217-company CSE Rule 21(2)(b) notice against the exchange's current database and issuer-detail page:

| CSE research ID | Issuer | Scrip | CSE database observation | Additional detail-page observation |
|---|---|---:|---|---|
| CSE217-009 | ASEAN INDUSTRIAL STRUCTURES LTD | 11139 | De-listed; initial listing 1996-07-08; paid-up capital Rs. 233,170,000 | CIN NA; trading suspended; listing-agreement compliance marked compliant; BSE named as another exchange |
| CSE217-010 | ASHA AGRO INDUSTRIES LTD | 11107 | De-listed; initial listing 1993-09-28; paid-up capital Rs. 52,467,000 | CIN NA; trading suspended; listing-agreement non-compliant |
| CSE217-011 | ASHOK FASHIONS LTD | 11044 | De-listed; initial listing 1992-12-17; paid-up capital Rs. 84,360,560 | CIN NA; trading suspended; listing-agreement non-compliant |

Primary sources:
- CSE 2023 delisting notice: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf
- CSE database page: https://www.cse-india.com/listi/database/170
- CSE company detail page: https://www.cse-india.com/listi/company/160

### Evidence limitations
The exchange database and detail page expose different status fields/snapshots. For ASEAN, the database says De-listed while the detail page says trading suspended and compliant; for ASHA AGRO and ASHOK FASHIONS, the detail page says trading suspended and non-compliant while the database says De-listed. These are retained as separate observations, not silently reconciled. CSE detail page shows CIN NA for these issuers; no CIN, ISIN, BSE/NSE security continuity, successor, current legal status or investor entitlement is inferred. The 2023 notice is an exchange delisting notice under Rule 21(2)(b), not proof of dissolution or extinguishment of share ownership.

### Repository changes
- Updated exactly three existing rows (CSE217-009 to CSE217-011) in `cse-217-issuer-research-queue.csv`.
- Preserved the original 217-row population and issuer IDs; no duplicate issuers created.
- Captured CSE listing dates, paid-up capital, separate status observations, CIN gaps, source URLs and next research steps.
- No director PANs or personal contact data copied.

### Remaining
- These three records are partially researched, not fully verified issuer lineages.
- Continue CSE217-012 onward with official exchange and MCA identity evidence.
- Stage 1 annual-report and IEPF queues remain open; this batch does not reduce their counts.


## 15 December 2026 — Stage 1 validation repair and official-source boundary refresh

### CI diagnosis
- The latest site-check run on `f6e05d8e3546dffd7c175648a89c02975ec06e9e` stopped during the Python unit-test stage, before HTML/link checks or the 87 responsive browser checks could execute.
- Failing test: `test_cse_issuer_research_queue_preserves_notice_only_evidence`.
- Cause: three CSE status notes used the wording "do not establish", while the validator explicitly checks for "does not establish". This was a wording/schema-contract mismatch, not a new factual finding.
- Corrected the three existing rows CSE217-009 through CSE217-011 in `cse-217-issuer-research-queue.csv`; preserved the conflicting source observations and all unresolved status fields.
- Repair commit: `18bea2e0ed117a53096b6e6c305a53fb809e5c10`. Re-fetched the changed CSV after the commit. A fresh CI run is required; no test pass is claimed yet.

### Official-source boundary refresh
- MCA's IEPF services page lists IEPF-2 (unclaimed/unpaid amounts), IEPF-4 (shares and unclaimed/unpaid amounts), IEPF-5 (claim application) and the public search service. This supports the form-purpose labels only; it does not supply issuer-specific filings or prove any holder entitlement: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
- MCA FAQ explains IEPF form purposes and V3 filing process: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
- MCA's Data Framework dataset classification identifies IEPF-4 investor-wise records and IEPF-2 corporate entity/compliance master as restricted access (CAT-3). VARTA must not ingest or reproduce these personal/investor-wise records: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf#page=1
- CSE's live notices page currently lists notices dated 15-Dec-2026, including a delisting notice for Saumya Consultants Limited and a name-change notice from Ellora Trading Ltd to Vaxfab Enterprises Limited. These are new research leads outside the original 217-company 2023 cohort; they are not merged into that cohort and no legal lineage is inferred from the notice index alone: https://www.cse-india.com/Cse_notice/notice
- MCA's current strike-off archive is a separate legal-status evidence source. A strike-off list observation must be matched by exact CIN and date; it must not be inferred from exchange delisting: https://www.mca.gov.in/content/mca/global/en/data-and-reports/rd-roc-info/companies-struck-roc.html

### Stage 1 counters and limitations
- The existing CSE notice cohort remains 217 rows; this run did not add new cohort rows.
- The IEPF issuer/form workqueue remains a status queue, not a filing register. The 140 rows do not mean 140 filings.
- Annual-report work remains 350 issuer-period rows. The previously documented 10 reviewed periods remain the only counted reviews; restricted/inaccessible periods must not be described as not filed.
- No new issuer CIN, ISIN, security continuity, IEPF filing, transfer, shareholder or entitlement was verified in this run.

### Next gate
- Run all Python tests after the wording repair; then HTML/local-link checks and the full 87 viewport checks.
- Re-check CSV schema, unique IDs, cohort joins and source URLs.
- Continue Stage 1 only. Do not begin Stage 2 while Stage 1 identity, annual-report and issuer-level IEPF acceptance gates remain open.


## 15 December 2026 — CSE issuer record 12: Asia Pacific Financial Services

- Matched CSE217-012 to the official CSE database entry for scrip 011050: exact issuer name, database status De-listed, paid-up capital Rs. 50,000,000 and initial listing date 1994-08-05.
- The separate CSE company-detail page for scrip 11050 reports CIN NA, trading SUSPENDED, listing-agreement non-compliance and registered office 8 Camac Street, Shantiniketan, Calcutta 700017.
- The CSE archival Z-category list independently records the same historical registered-office address. This is a historical exchange-published contact observation, not a current address.
- Preserved the difference between the database De-listed status and the detail-page SUSPENDED trading/compliance fields. No CIN, ISIN, security continuity, successor, legal status or investor entitlement is inferred.
- Updated only CSE217-012 in `cse-217-issuer-research-queue.csv`; cohort remains 217 entries.
- Sources: https://www.cse-india.com/listi/database/170 ; https://www.cse-india.com/listi/company/160 ; https://www.cse-india.com/upload/download/List%20of%20Z%20Category%20Companies%20to%20be%20delisted%20from%20CSE.html ; original cohort notice https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf
- Next: obtain exact-name MCA/CIN and historical name evidence, original CSE delisting/admission documents and any BSE/NSE/ISIN/RTA records before making a lineage match.


## 15 December 2026 — 360px company-history tracker overflow hardening

- Inspected the current tracker markup, scoped responsive CSS, shared header CSS, browser test harness and latest site-check job logs.
- The latest observed CI failure (run 49534235434, commit 1e300ff4) occurred in Python unit tests before Playwright/mobile checks. It was a CSE evidence-wording assertion for VFS-0121, not a recorded 360px browser failure. The failing assertion expected the phrase “does not establish”; the row used “they do not establish”.
- Added a narrowly scoped <=480px tracker-header layout rule: header wraps, navigation occupies a bounded full-width row, links may wrap, and tracker headings/paragraphs can break long text. This is a preventive correction to the likely narrow viewport pressure point; it is not yet confirmed by a fresh 360px browser run.
- Commit: bc70dac6b11b082b839820398566995bdbd6d459. Changed HTML was re-fetched and the new rule confirmed.
- Current acceptance status: 87 viewport checks not yet verified on this revision; IEPF browser loading and full search/filter acceptance still require a successful latest-head browser run. No Stage 1 completion claim.


## 15 December 2026 — CI evidence wording repair

- The first post-fix site-check run (49537860970, commit bc70dac6) again failed before browser execution. Exact failure: CSE evidence unit test required the substring “does not establish”; Asia Pacific Financial Services row CSE217-012 said “they do not establish”. This was not a 360px browser failure.
- Updated only the sentence to “this evidence does not establish”, preserving the conflicting CSE status observations and unresolved classification.
- Data commit: 23c60b263653ff1c48e95e93bdf7339fd45540d9. CSE queue re-fetched; updated wording confirmed.
- The 360px CSS hardening commit is bc70dac6b11b082b839820398566995bdbd6d459. The responsive change has not yet passed browser tests; previous attempts did not reach Playwright because the unit test failed first.


## 15 December 2026 — Stage 1 scheduled-run re-audit: browser acceptance confirmed; national evidence remains open

### Repository head and scope
- Default branch head at audit start: `01e20196a9c259664249cfb0d5f7895e9682077b` (MCA sync outcome manifest).
- Work remained confined to Stage 1 in this repository. No Stage 2–5 work or new product features were started.
- README identifies the public Forgotten Shareholders page and describes the wider VARTA platform; this audit does not treat the README as a release certification.

### Browser and mobile evidence
- Site-check run `49547457080`, on commit `972f04b134559cb41510808a82ab8eee302bb1d9`, completed successfully.
- Job `Validate HTML, links and mobile rendering`: success.
- Logs explicitly report: 87 responsive page/viewport checks passed across 29 pages and 3 widths; functional smoke checks completed for nine recovery journeys.
- Logs also report 169 HTML files parsed and all local href/src targets and sitemap URLs present.
- Active OCR reset test terminated the real worker; session fields remained cleared and no stale OCR result was written.
- This validates the tracker mobile correction on the tested revision. The latest head `01e20196` changes only the OGD sync outcome manifest after that site-check commit; no site-check run for that exact latest SHA was present in the fetched Actions run list at this audit.
- The browser run is successful evidence for the recorded suite; it does not replace a separate human accessibility audit or guarantee every external browser/device combination.

### Deployment and mirror
- GitHub Pages deployment run `49547670158` on latest head `01e20196a9c259664249cfb0d5f7895e9682077b`: all build, report-build-status and deploy jobs succeeded.
- GitLab mirror run `49547457045` on parent commit `972f04b134559cb41510808a82ab8eee302bb1d9`: mirror job and its authentication/push steps succeeded.
- No successful GitLab mirror run for the later latest head `01e20196` was found in the fetched latest Actions runs. Latest-head mirror status therefore remains not confirmed.

### Live default-branch register counts
Counts were freshly fetched from the repository and count CSV data rows (header excluded):
- CSE notice research queue: 217 rows, 27 columns.
- Annual issuer-year coverage: 350 rows, 12 columns.
- IEPF issuer/form filing index: 140 rows, 16 columns.
- Issuer verification register: 121 rows, 16 columns.
- Issuer security history: 79 rows, 14 columns.
- Company history events: 31 rows, 20 columns.
- Public issuer-level IEPF disclosures: 3 rows, 10 columns.
- OGD company-master candidates: 70 rows, 20 columns.
- Issuer identity evidence register: 94 rows, 9 columns (re-fetched separately in this audit).
- CSE queue retains its 217-entry cohort. These rows are research tasks/observations, not 217 completed issuer lineages.
- The 140 IEPF rows remain issuer/form workqueue records; they are not 140 filings. The 3 public disclosure rows are distinct aggregate issuer-level observations and must not be expanded into investor-wise data.
- The 350 annual-report rows remain issuer-period checks. The latest progress entry still records 10 actually reviewed and 340 outstanding; no new annual report was reviewed in this run.
- The 121 issuer-verification rows are not 121 verified legal identities. Identity evidence and security-history observations must be reconciled issuer by issuer.

### Source URL and access assessment
- The 217 CSE queue rows carry a common official CSE notice URL; some researched rows also carry official CSE database/detail-page URLs. URL presence is not the same as a fresh HTTP reachability or document-content validation for every row.
- The 3 public IEPF disclosure records have issuer/exchange source URLs. Their notes distinguish issuer indexes and pre-transfer notices from proof of completed IEPF transfer or IEPF-4 filing.
- MCA IEPF investor-wise CAT-3 records remain restricted and were not accessed, copied or exposed.
- OGD sync run `49547457092` failed at HTTPS connectivity to `api.data.gov.in` after DNS resolution; API query and candidate import steps were skipped. The API key secret was configured according to the workflow's key-presence check. This is a runner-to-host timeout, not evidence of a wrong key or of missing companies.
- OGD manifest at latest head records 70 candidate rows, unknown dataset vintage, no successful sync and scope limited to the SEBI 1999 starter cohort.

### Stage 1 decision
Passed in the tested revision: responsive browser suite (87 checks), nine functional smoke journeys, HTML/local-link/sitemap validation, active OCR reset, and Pages deployment on latest head.
Still open: latest-head GitLab mirror confirmation; fresh site-check on exact latest head; exhaustive issuer identity/CIN/name/security reconciliation; 340 outstanding annual-report periods; 140 issuer/form filing checks (with restricted/inaccessible kept distinct); source URL content validation beyond URL presence; and national OGD import.
No national coverage or Stage 1 completion is claimed. Stage 2–5 remain frozen.

### Next action
- Re-run site checks against latest head if a workflow-dispatch/write path is available; otherwise retain the successful parent-revision test evidence and explicitly keep exact-head CI pending.
- Confirm GitLab mirror for latest head.
- Continue Stage 1 primary-source issuer research and annual-report review in bounded batches; never infer filing/transfer/entitlement from absence, a queue row, annual-report schedule, delisting or public notice.


## 15 December 2026 — CSE issuer records 6–8: official exchange database evidence

- Re-fetched the 217-row CSE lineage queue and reviewed the next three exact-name entries against official CSE database records.
- CSE217-006 ANAND COTSPIN LTD: official CSE database scrip 011095, database status De-listed, paid-up capital Rs. 70,000,000, listing date 1994-08-19.
- CSE217-007 ANKIT YARNS LTD: official CSE database scrip 011096, database status De-listed, paid-up capital Rs. 41,253,100, listing date 1994-04-01. The separate CSE company-detail page reports initial listing 03-Apr-1994, trading SUSPENDED, listing-agreement non-compliant and CIN NA. Both source observations are preserved; date/status discrepancy is not silently resolved.
- CSE217-008 ARIHANT THERMOWARE LTD: official CSE database scrip 011274, database status De-listed, paid-up capital Rs. 91,587,000, listing date 1994-09-28; the 2023 CSE Rule 21(2)(b) notice independently records the same issuer name and scrip.
- Updated only these three queue rows. No CIN, ISIN, successor, current legal status, cross-exchange security continuity or investor entitlement was inferred. All three remain partially verified pending primary MCA and original security/admission/delisting evidence.
- Sources: https://www.cse-india.com/listi/database/100 ; https://www.cse-india.com/listi/company/100 ; https://www.cse-india.com/listi/database/150 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf
- Queue commit: b4e5f9211e4ee4ce1e918e728b6c74765144679a. Updated CSV re-fetched from main; all three records and the Ankit Yarns discrepancy confirmed.
- Next: continue exact-name primary-source batches; obtain MCA CIN/name history and issuer/security evidence before any identity merge.


## 15 December 2026 — CSE issuer records 13–16: official exchange database evidence

- Reviewed the next four names in the 217-company CSE notice against the official CSE company database.
- CSE217-013 ATMA STEELS LTD: scrip 011034; database status De-listed; paid-up capital Rs. 36,787,500; listing date 1990-11-29.
- CSE217-014 AURANGABAD PAPER MILLS LTD: scrip 011115; database status De-listed; paid-up capital Rs. 58,141,380; listing date 1991-03-23.
- CSE217-015 B C L FINANCIAL SERVICES LTD: scrip 012051; database status De-listed; paid-up capital Rs. 53,754,000; listing date 1994-12-29.
- CSE217-016 B T W INDUSTRIES LTD: scrip 012031; database status De-listed; paid-up capital Rs. 342,750,000; listing date 1992-09-04.
- Updated only these four rows with exact-name exchange observations and source URLs. All remain partially verified: CSE database status is not a CIN match, security continuity, current legal status, successor, or investor entitlement.
- Sources: https://www.cse-india.com/listi/database/150 ; https://www.cse-india.com/listi/database/200 ; https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf
- Queue commit: 78f81bc338be3d0fe12957a5b0af41aa23ae5f54. Fresh site-check on the prior data revision exposed a test wording assertion for CSE217-007; fixed in commit 5a65d6a625139a533bb85119b82ea9107e3ce4da. The later queue update is now awaiting its own full validation.
- Next: continue CSE primary-source review in bounded batches; reconcile exact CIN and security identifiers from MCA/SEBI/issuer records before any lineage promotion.


## 15 December 2026 — CSE issuer records 13–20: official exchange database batch

- Added exact-name CSE database observations for notice serials 13–20 where the official exchange database provided a matching issuer record.
- CSE217-013 ATMA STEELS LTD — scrip 011034; De-listed; paid-up capital Rs. 36,787,500; listing date 1990-11-29.
- CSE217-014 AURANGABAD PAPER MILLS LTD — scrip 011115; De-listed; paid-up capital Rs. 58,141,380; listing date 1991-03-23.
- CSE217-015 B C L FINANCIAL SERVICES LTD — scrip 012051; De-listed; paid-up capital Rs. 53,754,000; listing date 1994-12-29.
- CSE217-016 B T W INDUSTRIES LTD — scrip 012031; De-listed; paid-up capital Rs. 342,750,000; listing date 1992-09-04.
- CSE217-017 BAGRI MINERALS And CHEMICALS LTD — scrip 012056; De-listed; paid-up capital Rs. 72,001,000; listing date 1995-03-30.
- CSE217-018 BALAJI STEEL TUBES And PIPES LTD — scrip 012089; De-listed; paid-up capital Rs. 64,083,100; listing date 1994-11-17.
- CSE217-019 BARAR VANSPATI LTD — scrip 012090; De-listed; paid-up capital Rs. 34,900,000; listing date 1992-02-17.
- CSE217-020 BASERA CEMENTS LTD — scrip 012077; De-listed; paid-up capital Rs. 64,806,000; listing date 1995-05-23.
- Each observation is exchange-reported historical evidence only. CIN, current legal status, security class/ISIN, successor, cross-exchange continuity, corporate actions and holder entitlement remain unresolved unless independently evidenced. No identity merges were made.
- Official source pages: https://www.cse-india.com/listi/database/150 ; https://www.cse-india.com/listi/database/200 ; https://www.cse-india.com/listi/database/210 ; https://www.cse-india.com/listi/database/220 ; https://www.cse-india.com/listi/database/240 ; original 217-company notice: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf
- Queue commits: 78f81bc338be3d0fe12957a5b0af41aa23ae5f54 (13–16), dbff1f8082081f822a6db9ed18206b61c803a893 (17–20). These changes are queued for automated checks/deployment.
- Next: keep moving through the official CSE cohort while resolving primary MCA/CIN and security evidence separately; no national coverage claim.


## 15 December 2026 — CSE issuer records 21–28: official exchange database batch

- Reviewed notice serials 21–28 against exact-name official CSE database entries and recorded the exchange observations in the CSE research queue.
- CSE217-021 BEMCO JACKS And ALLIED PRODUCTS LTD — scrip 012153; De-listed; paid-up capital Rs. 5,000,000; listing date 1986-11-13.
- CSE217-022 BEST BOARDS LTD — scrip 012158; De-listed; paid-up capital Rs. 44,900,000; listing date 1988-02-26.
- CSE217-023 BHARATPUR NUTRITIONAL PRODUCTS LTD — scrip 014025; De-listed; paid-up capital Rs. 15,000,000; listing date 1997-02-26.
- CSE217-024 BHUTTA PRINTING And ALLIED INDUSTRIES LTD — scrip 012081; De-listed; paid-up capital Rs. 47,600,000; listing date 1994-05-06.
- CSE217-025 BHUVAN TRIPURA INDUSTRIES LTD — scrip 012053; De-listed; paid-up capital Rs. 150,000,000; listing date 1995-01-20.
- CSE217-026 BLUE DIAMOND SECURITIES And FINANCE LTD — scrip 012083; De-listed; paid-up capital Rs. 51,500,000; listing date 1995-08-18.
- CSE217-027 BONANZA PHARMACEUTICALS LTD — scrip 012021; De-listed; paid-up capital Rs. 34,500,000; listing date 1997-02-26.
- CSE217-028 BOSS TECHNOLOGIES LTD — scrip 012218; De-listed; paid-up capital Rs. 340,000,000; listing date 1997-02-26.
- These are historical CSE observations only, not CIN/security identity or proof of current legal status, successor, IEPF filing, transfer or entitlement. All eight remain partially verified pending primary MCA and issuer/security records.
- Sources: https://www.cse-india.com/listi/database/250 ; https://www.cse-india.com/listi/database/290 ; https://www.cse-india.com/listi/database/310 ; https://www.cse-india.com/listi/database/350 ; official 2023 notice https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf
- Queue commit: 0247105cd07dbf90d3710a9dd2488af8c1ca1edf. The next serial, CSE217-029 BROTHER FLORATECH INDIA LTD, remains pending until an exact-name official exchange record is located.


## 15 December 2026 — CSE issuer records 29–36: official database and detail-page observations

- CSE217-029 BROTHER FLORATECH INDIA LTD — CSE scrip 012115; database status De-listed; paid-up capital Rs. 87,072,000; listing date 1996-09-02.
- CSE217-030 CARBON COMPOSITES INDIA LTD — scrip 013050; De-listed; paid-up capital Rs. 42,794,520; listing date 1993-04-05.
- CSE217-031 CAUVERY SOFTWARE ENGINEERING SYSTEM LTD — scrip 013076; De-listed; paid-up capital Rs. 85,660,000; listing date 1993-09-08.
- CSE217-032 CAWNPORE SUGAR WORKS LTD — scrip 013020; database says De-listed; paid-up capital Rs. 3,600,000; database listing date 1997-02-26. Separate company-detail page says CIN NA, initial listing 28-Feb-1997, trading SUSPENDED and listing non-compliant.
- CSE217-033 CHAIN IMPEX LTD — scrip 013059; database says De-listed; paid-up capital Rs. 36,996,000; database listing date 1994-02-05. Separate company-detail page says CIN NA, initial listing 0000-00-00, trading SUSPENDED and listing non-compliant.
- CSE217-034 CHINAR EXPORTS LTD — scrip 013179; database says De-listed; paid-up capital Rs. 99,800,000; database listing date 1994-06-16. Separate company-detail page says CIN NA, initial listing 18-Jun-1994, trading SUSPENDED and listing non-compliant.
- CSE217-035 CILSON FINANCE And INVESTMENT LTD — scrip 013069; De-listed; paid-up capital Rs. 31,941,000; listing date 1995-08-03.
- CSE217-036 CILSON ORGANICS LTD — scrip 013326; De-listed; paid-up capital Rs. 160,192,000; listing date 1997-02-28.
- CSE company database and detail pages are preserved as separate exchange observations where they disagree. No CIN, successor, ISIN, cross-exchange lineage, current legal status or entitlement is inferred.
- Sources: https://www.cse-india.com/listi/database/350 ; https://www.cse-india.com/listi/database/390 ; https://www.cse-india.com/listi/database/370 ; https://www.cse-india.com/listi/database/380 ; https://www.cse-india.com/listi/database/400 ; https://www.cse-india.com/listi/database/420 ; company-detail pages https://www.cse-india.com/listi/company/400 and https://www.cse-india.com/listi/company/420.
- Queue commit: 842c7cda805c298724f4f977c672912fb9b78632. These 8 entries remain partially verified pending MCA CIN/name history and original security evidence.


## 15 December 2026 — CSE issuer records 37–44: official database observations

- CSE217-037 CODURAS EXPORTS LTD — scrip 013096; database De-listed; paid-up capital Rs. 88,500,000; listing date 1996-01-18. CSE detail page separately gives 20-Jan-1996, CIN NA, trading SUSPENDED and non-compliant listing agreement.
- CSE217-038 CRYSTAL CREDIT CORPORATION LTD — scrip 013086; De-listed; paid-up capital Rs. 71,005,400; listing date 1995-06-15.
- CSE217-039 DAMANIA CAPITAL MARKETS LTD — scrip 014033; De-listed; paid-up capital Rs. 190,000,000; listing date 1995-03-06.
- CSE217-040 DEWAN STEELS LTD — scrip 014044; database De-listed; paid-up capital Rs. 138,952,000; listing date 1994-11-17. CSE detail page separately gives 19-Nov-1994, CIN NA, trading SUSPENDED, non-compliant listing agreement and UPSE as another exchange.
- CSE217-041 DHAR INDUSTRIES LTD — scrip 014129; De-listed; paid-up capital Rs. 95,007,000; listing date 1994-11-17.
- CSE217-042 DIARUZA EXPORTS LTD — scrip 014036; De-listed; paid-up capital Rs. 33,683,000; listing date 1997-02-26.
- CSE217-043 DYNACHEM PHARMACEUTICALS EXPORTS LTD — scrip 014131; De-listed; paid-up capital Rs. 115,785,000; listing date 1997-02-26.
- CSE217-044 EGGRO PAPER MOULDS LTD — scrip 015030; De-listed; paid-up capital Rs. 38,025,000; listing date 1995-07-04.
- CSE database/detail discrepancies retained separately. These are historical exchange observations only, not CIN, security continuity, current legal status or holder entitlement.
- Sources: https://www.cse-india.com/listi/database/400 ; /listi/database/440 ; /listi/database/480 ; /listi/database/500 ; /listi/database/510 ; /listi/database/520 ; /listi/database/580 ; /listi/database/600 ; detail pages /listi/company/440 and /listi/company/520.
- Queue commit: b31b96cbc3758a164aee4d94c5489ff4f9f973ad. All eight remain partially verified pending primary MCA/CIN and security evidence.


## 15 December 2026 — CSE issuer records 45–52: official database batch

- CSE217-045 EIDER INFOTECH LTD — scrip 015205; De-listed; paid-up capital Rs. 199,900,000; listing date 1997-02-26.
- CSE217-046 ELEGANT PHARMACEUTICALS LTD — scrip 015210; De-listed; paid-up capital Rs. 44,000,000; listing date 1993-05-28.
- CSE217-047 ELITE APPLIANCES LTD — scrip 015052; De-listed; paid-up capital Rs. 30,356,000; listing date 1997-02-26.
- CSE217-048 EPIC ENZYMES PHARMACEUTICAL And INDST. CHEM. LTD — no exact-name match found in the returned official CSE database search results during this pass; left pending rather than substituting a similarly named issuer.
- CSE217-049 G P INDUSTRIES LTD — scrip 017073; De-listed; paid-up capital Rs. 73,090,000; listing date 1994-03-30.
- CSE217-050 GANESH FOUNDRY And CASTINGS LTD — scrip 017075; De-listed; paid-up capital Rs. 44,020,000; listing date 1997-02-26.
- CSE217-051 GEMINI AGRITECH LTD — scrip 017178; De-listed; paid-up capital Rs. 48,745,000; listing date 1997-02-26.
- CSE217-052 GLORIA CHEMICALS INDUSTRICES LTD — scrip 017144; De-listed; paid-up capital Rs. 15,750,000; listing date 1981-08-19.
- Source pages: https://www.cse-india.com/listi/database/590 ; /listi/database/610 ; /listi/database/690 ; /listi/database/710 ; /listi/database/760.
- These are historical exchange observations only; CIN, ISIN/security lineage, legal continuity, successor, current legal status and holder entitlement remain unverified. Seven rows were updated; EPIC ENZYMES remains pending pending exact evidence.
- Queue commit: 6cf163c3df1e122528839e0ef19b9dcc08f681df. Earlier CSE CI wording issue on rows 32–34, 37 and 40 was corrected in commit 6d9c08b0466266f95f606a0627c5f88336193944; full test rerun is required on the latest head.


## 15 December 2026 — CSE issuer records 53–60: official database observations

- CSE217-053 GLORY CHEMICALS LTD — scrip 017090; De-listed; paid-up capital Rs. 12,000,000; listing date 1996-02-27.
- CSE217-054 GODAVERI CERAMICS LTD — no exact-name official CSE database result located in this pass; remains pending.
- CSE217-055 GOLD MULTIFAB LTD — scrip 017091; De-listed; paid-up capital Rs. 50,374,000; listing date 1996-05-09.
- CSE217-056 GOLDEN FERTILIZER LTD — scrip 017079; De-listed; paid-up capital Rs. 105,083,000; listing date 1997-02-26.
- CSE217-057 GUJARAT INVESTMENT CASTINGS LTD — scrip 017084; De-listed; paid-up capital Rs. 52,900,000; listing date 1997-02-26.
- CSE217-058 H P M INDUSTRIES LTD — scrip 018080; database De-listed, paid-up capital Rs. 75,212,000, listing date 1996-04-02. Separate detail page says 04-Apr-1996, CIN NA, trading SUSPENDED and non-compliant.
- CSE217-059 HALLMARK HEALTHCARE LTD — scrip 018054; database De-listed, paid-up capital Rs. 16,390,000, listing date 1992-05-14. Separate detail page says 16-May-1992, CIN NA, trading SUSPENDED and non-compliant.
- CSE217-060 HAMCO MINING And SMELTING LTD — scrip 018028; De-listed; paid-up capital Rs. 58,900,000; listing date 1993-05-28.
- CSE database/detail observations remain separate; no CIN, security continuity, current legal status or entitlement inferred. Seven rows updated; Godavari Ceramics left pending.
- Sources: https://www.cse-india.com/listi/database/730 ; /listi/database/740 ; /listi/database/800 ; /listi/database/810 ; detail page https://www.cse-india.com/listi/company/800.
- Queue commit: bc71ac6cb3b6cbbed2c3c06c26d104a5c75276c2. Latest CSE CI wording correction commit: 6d9c08b0466266f95f606a0627c5f88336193944; latest full-head checks still need confirmation.


## 15 December 2026 — CSE issuer records 61–69: official database batch

- CSE217-061 HANSAFLON PLASTO CHEM LTD — scrip 018055; De-listed; paid-up capital Rs. 65,600,000; listing date 1993-06-19.
- CSE217-062 HARIPARVAT MERRY LAND And RESORTS LTD — scrip 018056; De-listed; paid-up capital Rs. 30,239,000; listing date 1994-09-09.
- CSE217-063 HARRINGTONS INDUSTRIES LTD — scrip 018135; De-listed; paid-up capital Rs. 79,105,400; listing date 1995-10-12.
- CSE217-064 HARYANA SURAJ MALTINGS LTD — scrip 018058; De-listed; paid-up capital Rs. 55,819,000; listing date 1994-05-27.
- CSE217-065 HERMAN MILKFOODS LTD — scrip 018060; De-listed; paid-up capital Rs. 86,222,000; listing date 1994-08-05.
- CSE217-066 HEXONE PHARMACEUTICALS LTD — scrip 018061; De-listed; paid-up capital Rs. 37,401,000; listing date 1993-03-06.
- CSE217-067 HIND WIRE INDUSTRIES LTD — exact-name match not located on checked official CSE database page; remains pending.
- CSE217-068 HINDUSTAN AGRO CHEMICALS LTD — exact-name match not located on checked official CSE database page; remains pending.
- CSE217-069 H-LON HOSIERY LTD — scrip 018348; De-listed; paid-up capital Rs. 81,438,000; listing date 1993-03-11.
- Source: CSE official database page https://www.cse-india.com/listi/database/810. Database describes records as latest information available with the Exchange and disclaims errors/omissions. Historical exchange observations only; no CIN, security continuity, successor, current legal status or investor entitlement inferred.
- Queue commit: 151976d5d1d1b21f35f5e69d4ec15cef4be04858. Seven rows advanced to partially verified; two remain pending.


## 15 December 2026 — CSE issuer records 70–80: official database and detail-page batch

- CSE217-070 INCAB INDUSTRIES LTD — scrip 019036; database De-listed; paid-up capital Rs. 432,716,950; database listing date 1990-05-17. Separate detail page gives 19-May-1990, CIN NA, trading SUSPENDED and non-compliant. Discrepancy retained.
- CSE217-071 INDIAN POLYFINS LTD — scrip 019077; De-listed; paid-up capital Rs. 44,166,670; listing date 1997-02-26.
- CSE217-072 INDO AMERICAN CEMENT CORPORATION LTD — scrip 019270; De-listed; paid-up capital Rs. 130,000,000; listing date 1993-09-08.
- CSE217-073 INDO BOSCH GEMS And JEWELLERY LTD — scrip 019081; De-listed; paid-up capital Rs. 53,000,000; listing date 1993-11-12.
- CSE217-074 INDO BRITAIN AGRO FARMS LTD — scrip 019053; De-listed; paid-up capital Rs. 66,493,000; listing date 1995-07-26.
- CSE217-075 INDO VANILLON CHEMICALS LTD — scrip 019091; De-listed; paid-up capital Rs. 62,421,000; listing date 1995-11-17.
- CSE217-076 INDO-GERMA PRODUCTS LTD — scrip 019048; De-listed; paid-up capital Rs. 54,000,000; listing date 1995-04-27.
- CSE217-077 INSUTECH INDIA LTD — scrip 019097; De-listed; paid-up capital Rs. 52,176,900; listing date 1997-02-26.
- CSE217-078 J V G DEPARTMENTAL STORES LTD — scrip 020244; database De-listed; paid-up capital Rs. 165,473,000; listing date 1997-04-11. Separate detail page reports CIN NA, SUSPENDED trading, non-compliance and no listing date.
- CSE217-079 JAYANTI BUSINESS MACHINES LTD — scrip 020055; database De-listed; paid-up capital Rs. 192,621,000; listing date 1994-04-01. Separate detail page reports CIN NA, 0000-00-00 listing date, SUSPENDED trading and non-compliance.
- CSE217-080 JENSON And NICHOLSON FINANCIAL SERVICES LTD — scrip 020023; CSE database reports Suspended, paid-up capital Rs. 81,904,920 and listing date 1993-04-20; 2023 notice includes this issuer/scrip but does not establish final delisting outcome.
- Sources: CSE database pages https://www.cse-india.com/listi/database/890 ; /listi/database/900 ; /listi/database/980 ; /listi/database/1020 ; detail pages https://www.cse-india.com/listi/company/900 ; /listi/company/960 ; /listi/company/1000 ; 2023 delisting notice https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf.
- These are exchange observations only. CIN, ISIN/security continuity, successor, current legal status and holder entitlement remain unverified. Eleven records advanced to partial review, with status conflicts retained.
- Queue commit: 3ccfabe1b2cb9972e49aea34e2ade696b520499a.


## 15 December 2026 — CSE issuer records 81–89: official database batch

- CSE217-081 JERSEY INDIA LTD — scrip 020058; database De-listed; paid-up capital Rs. 106,007,000; listing date 1997-02-26. Detail page separately reports 28-Feb-1997, CIN NA, SUSPENDED and non-compliant.
- CSE217-082 JHUNJHUNWALA VANASPATI LTD — scrip 020059; De-listed; paid-up capital Rs. 70,969,000; listing date 1997-02-26. Detail page separately reports 28-Feb-1997, CIN NA, SUSPENDED and non-compliant.
- CSE217-083 JIWAN FLORA LTD — scrip 020060; De-listed; paid-up capital Rs. 83,039,200; database listing date 1995-09-20. Detail page separately reports 22-Sep-1995, CIN NA, SUSPENDED and non-compliant.
- CSE217-084 K M CAPITAL LTD — scrip 021042; De-listed; paid-up capital Rs. 37,089,000; database listing date 1995-05-23. Detail page separately reports 25-May-1995, CIN NA, SUSPENDED and non-compliant.
- CSE217-085 KALINGA CEMENT LTD — no exact-name CSE database result confirmed in this batch; remains pending.
- CSE217-086 KANHA VANASPATI LTD — scrip 021063; De-listed; paid-up capital Rs. 36,075,000; listing date 1991-01-11.
- CSE217-087 KEDIA DISTILLERIES LTD — no exact-name CSE database result confirmed in this batch; remains pending.
- CSE217-088 KHAITAN OVERSEAS And FINANCE LTD — scrip 021140; De-listed; paid-up capital Rs. 10,000,000; listing date 1997-02-26.
- CSE217-089 KHAITAN PAPER MACHINES LTD — scrip 021026; De-listed; paid-up capital Rs. 37,950,000; listing date 1997-02-26.
- Sources: CSE database pages https://www.cse-india.com/listi/database/1010 ; /listi/database/1020 ; /listi/database/1040 ; /listi/database/1050 ; /listi/database/1080 ; /listi/database/1090 ; detail pages /listi/company/1020 and /listi/company/1040.
- These remain exchange-level observations only; CIN, security/ISIN continuity, successor, final legal status and holder entitlement not established. Seven entries advanced to partial review; two remain pending.
- Queue commit: 2b7fe24b8f535ab8b82d1553ac75bd9e9ef8c8ac.


## 15 December 2026 — CSE issuer records 101–120: official database batch

- CSE217-101 M B INDUSTRIES LTD — scrip 023047; De-listed; paid-up capital Rs. 102,945,000; listing date 1994-12-08.
- CSE217-102 M S SHOES EAST LTD — scrip 023033; De-listed; paid-up capital Rs. 221,189,470; listing date 1994-03-11.
- CSE217-103 MAA LEAFIN And CAPITAL LTD — scrip 023476; De-listed; paid-up capital Rs. 51,814,000; listing date 1996-05-06.
- CSE217-104 MAHADEV AGRO INDUSTRIES LTD — scrip 023430; De-listed; paid-up capital Rs. 80,019,000; listing date 1994-11-17.
- CSE217-105 MAHADEV CORPORATION I LTD — scrip 023193; database De-listed; paid-up capital Rs. 136,910,000; database listing date 1995-10-11. Separate detail page reports 13-Oct-1995, CIN NA, trading SUSPENDED and non-compliant.
- CSE217-106 MALVIKA STEEL LTD — scrip 023056; De-listed; paid-up capital Rs. 1,962,470,000; listing date 1995-07-06.
- CSE217-107 MANGAL FINANCE LTD — scrip 023050; De-listed; paid-up capital Rs. 50,000,000; listing date 1997-02-26.
- CSE217-108 MANMADE SPINNERS I LTD — scrip 023474; De-listed; paid-up capital Rs. 65,035,000; listing date 1996-05-09.
- CSE217-109 MANSUKH INDUSTRIES LTD — scrip 023487; De-listed; paid-up capital Rs. 140,000,000; listing date 1997-02-26.
- CSE217-110 MARDIA CHEMICALS LTD — scrip 023433; De-listed; paid-up capital Rs. 399,027,000; listing date 1993-05-28.
- CSE217-111 MARDIA STEEL LTD — scrip 023051; De-listed; paid-up capital Rs. 334,226,030; listing date 1993-10-09.
- CSE217-112 MARNITE POLYCAST LTD — scrip 023046; De-listed; paid-up capital Rs. 161,258,000; listing date 1994-12-08.
- CSE217-113 MARUTI PLASTICS LTD — scrip 023913; database De-listed; paid-up capital Rs. 66,300,000; database listing date 1993-12-24. Separate detail page reports 26-Dec-1993, CIN NA, trading SUSPENDED and non-compliant.
- CSE217-114 MECA QUILTS LTD — scrip 023471; De-listed; paid-up capital Rs. 59,164,000; listing date 1996-05-10.
- CSE217-115 METAL BOX INDIA LTD — scrip 023007; De-listed; paid-up capital Rs. 196,599,660; listing date 1997-02-26.
- CSE217-116 MEWAR MARBLE LTD — scrip 023141; De-listed; paid-up capital Rs. 14,400,000; listing date 1989-04-28.
- CSE217-117 MIDLAND PLASTICS LTD — scrip 023442; De-listed; paid-up capital Rs. 39,446,000; listing date 1992-11-20.
- CSE217-118 MITHILA STEEL INDUSTRIES LTD — scrip 023445; database De-listed; paid-up capital Rs. 42,046,000; database listing date 1994-06-16. Separate detail page reports 18-Jun-1994, CIN NA, trading SUSPENDED and non-compliant.
- CSE217-119 MUKUND SYNTEX LTD — scrip 023451; De-listed; paid-up capital Rs. 43,087,000; listing date 1994-05-27.
- CSE217-120 NAGARJUNA INSTITUTE OF SOFTWARE TECHNOLOGY LTD. — scrip 024035; De-listed; paid-up capital Rs. 96,800,000; listing date 1994-01-15.
- Sources: https://www.cse-india.com/listi/database/1220 ; /listi/database/1240 ; /listi/database/1270 ; /listi/database/1280 ; /listi/database/1300 ; /listi/database/1320 ; /listi/database/1340 ; /listi/database/1360 ; /listi/database/1370 ; /listi/database/1410 ; /listi/database/1430 ; detail pages /listi/company/1260 ; /listi/company/1320 ; /listi/company/1380.
- All are exchange-level observations only; no CIN, ISIN/security continuity, successor, current legal status or holder entitlement is inferred. Twenty entries advanced to partial review.
- Queue commit: 7f2f724c6f39edfe69ee9c4a30f72e343c4a1758.


## 15 December 2026 — CSE issuer records 121–140: official database/detail batch

- CSE217-121 NAPA PAPERS LTD — scrip 024076; De-listed; paid-up capital Rs. 82,089,000; listing date 1995-09-12.
- CSE217-122 NATCO POLYPLAST LTD — scrip 024129; De-listed; paid-up capital Rs. 104,090,360; listing date 1995-03-06.
- CSE217-123 NOBLE BROTHERS IMPEX LTD — scrip 024074; De-listed; paid-up capital Rs. 55,385,000; listing date 1995-06-30.
- CSE217-124 NORTECH INDIA LTD — scrip 024135; De-listed; paid-up capital Rs. 42,795,000; listing date 1992-09-04.
- CSE217-125 NOVA ELECTRO MAGNETICS LTD — database De-listed; paid-up capital Rs. 164,105,000; database listing date 1992-10-14. Detail page separately says 16-Oct-1992, CIN NA, SUSPENDED, non-compliant and UPSE as another exchange.
- CSE217-126 NOVA STEEL INDIA LTD — scrip 024104; De-listed; paid-up capital Rs. 469,745,420; listing date 1993-01-20.
- CSE217-127 OCEAN INFRASTRUCTURE LTD — database De-listed; paid-up capital Rs. 77,000,000; database listing date 2019-11-14. Detail page separately says 26-Sep-1995, CIN NA, SUSPENDED and non-compliant.
- CSE217-128 ORDE TEXTILES LTD — database De-listed; paid-up capital Rs. 130,000,000; database listing date 1994-03-11. Detail page separately says 13-Mar-1994, CIN NA, SUSPENDED and non-compliant.
- CSE217-129 ORIENTAL REMEDIES And HERBALS LTD — scrip 025027; De-listed; paid-up capital Rs. 31,200,000; listing date 1995-04-27.
- CSE217-130 ORIGIN AGROSTAR LTD — database De-listed; paid-up capital Rs. 132,447,000; database listing date 1995-10-26. Detail page separately says 28-Oct-1995, CIN NA, SUSPENDED and non-compliant.
- CSE217-131 OSWAL SPINNING And WEAVING MILLS LTD — exact-name CSE database/detail match not confirmed in this pass; remains pending.
- CSE217-132 PARAKARAM TECHNOFAB LTD — exact-name CSE database/detail match not confirmed in this pass; remains pending.
- CSE217-133 PATODIA POLYTEX LTD — detail scrip 026137; CIN NA; initial listing 05-Mar-1994; SUSPENDED/non-compliant; paid-up capital Rs. 57,323,750. The 2023 notice lists it for delisting; final outcome unresolved.
- CSE217-134 PENTA CAPSULES LTD — detail scrip 026050; CIN NA; initial listing 21-Jul-1995; SUSPENDED/non-compliant; paid-up capital Rs. 74,069,000. Notice-list inclusion is not final-outcome proof.
- CSE217-135 POLAR MARMO AGGLOMERATES LTD — detail scrip 026148; CIN NA; initial listing 14-Jul-1991; SUSPENDED/non-compliant; paid-up capital Rs. 118,604,370. Notice-list inclusion is not final-outcome proof.
- CSE217-136 PREMIER LAMINATES LTD — database De-listed; paid-up capital Rs. 30,081,000; database date 1995-08-24. Detail page separately says 26-Aug-1995, CIN NA, SUSPENDED and non-compliant.
- CSE217-137 PREMIER TUBES LTD — database De-listed; paid-up capital Rs. 9,000,000; database date 1997-02-26. Detail page separately says 10-Jul-1983, CIN NA, SUSPENDED and non-compliant; date discrepancy retained.
- CSE217-138 PREMIUM INDUSTRIES INDIA LTD — scrip 026034; De-listed; paid-up capital Rs. 98,769,000; listing date 1994-10-07.
- CSE217-139 PRIMUS CHEMICALS LTD — scrip 026169; De-listed; paid-up capital Rs. 87,119,000; listing date 1996-01-24.
- CSE217-140 PRISM MILLS LTD — scrip 026156; De-listed; paid-up capital Rs. 50,000,000; listing date 1994-05-06.
- Sources: https://www.cse-india.com/listi/database/1430 ; /listi/database/1440 ; /listi/database/1470 ; /listi/database/1480 ; /listi/database/1500 ; /listi/database/1530 ; /listi/database/1700 ; detail pages /listi/company/1520 ; /listi/company/1540 ; /listi/company/1560 ; /listi/company/1620 ; /listi/company/1660 ; /listi/company/1680.
- Eighteen records advanced to partial review; OSWAL SPINNING and PARAKARAM remain pending. All exchange evidence remains distinct from legal identity, security continuity, final delisting outcome and holder entitlement.
- Queue commit: 77b2c7481bfdff70350077361041f70258493eff.


## 15 December 2026 — CSE issuer records 90–100: official database/detail batch

- CSE217-090 KIRAN OVERSEAS EXPORTS LTD — scrip 021068; database De-listed; paid-up capital Rs. 288,500,000; database date 1994-03-11. Detail page separately reports 13-Mar-1994, CIN NA, SUSPENDED and non-compliant.
- CSE217-091 KNITWORTH EXPORTS LTD — scrip 021088; database De-listed; paid-up capital Rs. 51,002,000; database date 1996-03-15. CSE detail page reports candidate CIN L17111WB1994PLC065138, initial listing 17-Mar-1996, SUSPENDED and non-compliant. Candidate CIN recorded as CSE-reported only; MCA validation outstanding.
- CSE217-092 KRIPAL SPRINGS INDIA LTD — scrip 021090; De-listed; paid-up capital Rs. 50,742,000; database date 1996-06-20. Detail page separately reports 22-Jun-1996, CIN NA, SUSPENDED and non-compliant.
- CSE217-093 KRISONS ELECTRONIC SYSTEMS LTD — scrip 021076; De-listed; paid-up capital Rs. 71,051,430; database date 1993-09-08. Detail page separately reports 10-Sep-1993, CIN NA, SUSPENDED and non-compliant.
- CSE217-094 KUKAR SONS INDO-FRENCH EXPORTS LTD — scrip 021077; De-listed; paid-up capital Rs. 68,835,000; database date 1997-02-26. Detail page separately reports 28-Feb-1997, CIN NA, SUSPENDED and non-compliant.
- CSE217-095 KUSUM INGOT And ALLOYS LTD — scrip 021174; De-listed; paid-up capital Rs. 152,850,000; listing date 1991-03-28.
- CSE217-096 LA MEDICAL DEVICES LTD — scrip 022023; De-listed; paid-up capital Rs. 55,882,000; listing date 1995-03-06.
- CSE217-097 LILAC EXPORTS LTD — scrip 022015; De-listed; paid-up capital Rs. 33,900,000; database date 1997-02-26. Detail page separately reports 28-Feb-1997, CIN NA, SUSPENDED and non-compliant.
- CSE217-098 LOHIA POLYESTER LTD — scrip 022031; De-listed; paid-up capital Rs. 65,750,000; listing date 1992-11-05.
- CSE217-099 LUNAR DIAMONDS LTD — scrip 022032; De-listed; paid-up capital Rs. 96,600,000; listing date 1994-06-16.
- CSE217-100 LYONS INDUSTRIAL ENTERPRISES LTD — scrip 022039; De-listed; paid-up capital Rs. 106,100,000; listing date 1997-02-26.
- Sources: CSE database pages https://www.cse-india.com/listi/database/1100 ; /listi/database/1120 ; /listi/database/1160 ; /listi/database/1170 ; /listi/database/1210 ; /listi/database/1220 ; /listi/database/1240 ; detail pages /listi/company/1120 ; /listi/company/1140 ; /listi/company/1160 ; /listi/company/1200.
- Eleven entries advanced to partial review. All are exchange-level observations; the candidate CIN for KNITWORTH is CSE-reported and awaits MCA verification. No final legal status, security continuity or holder entitlement inferred.
- Queue commit: f753522813194b7a21f8e88153162dc09b0e7f83.


## 15 December 2026 — CSE issuer records 141–160: official database/detail batch

- CSE217-141 PROFITCORE PIPES LTD — scrip 026160; database De-listed; paid-up capital Rs. 34,916,000; database date 1995-09-12. Detail page separately reports 14-Sep-1995, CIN NA, SUSPENDED and non-compliant.
- CSE217-142 PRUDENTIAL STOCK And SECURITIES LTD — database scrip 026181, De-listed, paid-up capital Rs. 67,252,700, date 1996-05-03. Detail page reports CIN L67120WB1994PLC061959, date 05-May-1996, SUSPENDED/non-compliant and paid-up capital Rs. 144,886,700. CIN is CSE-reported candidate only; date/capital conflict unresolved.
- CSE217-143 PRUDENTIAL STOCK BROKING SERVICES LTD — database scrip 026174, De-listed, paid-up capital Rs. 50,000,000, date 1994-02-20. Detail page reports CIN L65993WB1990PLC050123, date 0000-00-00, SUSPENDED/non-compliant and paid-up capital Rs. 672,527,000. CIN candidate only; conflict unresolved.
- CSE217-144 QUALITY PHARMACEUTICALS LTD — scrip 027003; De-listed; paid-up capital Rs. 40,942,000; listing date 1994-05-06.
- CSE217-145 R C S VANASPATI INDUSTRIES LTD — scrip 028020; De-listed; paid-up capital Rs. 39,062,000; listing date 1991-07-03.
- CSE217-146 R E P L ENGINEERING LTD — scrip 028122; De-listed; paid-up capital Rs. 259,565,060; listing date 1992-09-04.
- CSE217-147 RADHIKA SPINNING MILLS LTD — database De-listed; paid-up capital Rs. 54,052,000; date 1995-09-29. Detail page separately reports 01-Oct-1995, CIN NA, SUSPENDED and non-compliant.
- CSE217-148 RAJASTHAN AMBUJA INDUSTRIES LTD — database De-listed; paid-up capital Rs. 120,000,000; date 1993-10-04. Detail page says CIN NA, SUSPENDED and non-compliant but no listing date.
- CSE217-149 RAJASTHAN BREWERIES LTD — database De-listed; paid-up capital Rs. 202,659,200; date 1994-11-18. Detail page separately reports 20-Nov-1994, CIN NA, SUSPENDED and non-compliant.
- CSE217-150 RAJINDER ALLOYS LTD — scrip 028126; De-listed; paid-up capital Rs. 48,077,000; listing date 1993-05-17.
- CSE217-151 RAJINDER PIPES LTD — scrip 028088; De-listed; paid-up capital Rs. 4,835,800,000; listing date 1990-11-08.
- CSE217-152 RAJINDER STEELS LTD — scrip 028127; De-listed; paid-up capital Rs. 501,773,800; listing date 1997-02-26.
- CSE217-153 RANAKPURJI EXPORTS And INDUSTRIES LTD — scrip 028098; De-listed; paid-up capital Rs. 46,660,000; listing date 1994-03-11.
- CSE217-154 RAVI HI-TECH LTD — database De-listed; paid-up capital Rs. 34,825,700; date 1991-12-30. Detail page separately reports 01-Jan-1992, CIN NA, SUSPENDED and non-compliant.
- CSE217-155 RAVILEELA DAIRY PRODUCTS LTD — database De-listed; paid-up capital Rs. 69,300,000; date 1994-04-14. Detail page confirms exact scrip/name and CIN NA; listing/status fields not fully exposed in the retrieved extract.
- CSE217-156 REAL VALUE APPLIANCES LTD — database De-listed; paid-up capital Rs. 124,300,000; date 1993-03-19. Detail page separately reports 21-Mar-1993, CIN NA, SUSPENDED and non-compliant.
- CSE217-157 REVATI ORGANICS LTD — database De-listed; paid-up capital Rs. 30,000,000; date 1994-05-27. Detail page separately reports 29-May-1994, CIN NA, SUSPENDED and non-compliant.
- CSE217-158 RISHABH AGRO INDUSTRIES LTD — scrip 028146; De-listed; paid-up capital Rs. 87,121,000; listing date 1994-01-15.
- CSE217-159 RITESH POLYESTERS LTD — scrip 028150; De-listed; paid-up capital Rs. 68,914,000; listing date 1995-05-31.
- CSE217-160 RUSODAY And CO LTD — scrip 028039; De-listed; paid-up capital Rs. 69,442,000; listing date 1994-02-17.
- Sources: CSE database pages https://www.cse-india.com/listi/database/1700 ; /listi/database/1750 ; /listi/database/1800 ; /listi/database/1850 ; /listi/database/1900 ; detail pages /listi/company/1720 ; /listi/company/1780 ; /listi/company/1820 ; /listi/company/1840.
- Twenty entries advanced to partial review. CINs for the two Prudential issuers are only CSE-reported candidate values; MCA validation remains open. All conflicts retained; no holder entitlement inferred.
- Queue commit: adf2a5d4af2285fd6e41695d03c116115c985314.


## 15 December 2026 — CSE issuer records 161–180: official database/detail batch

- CSE217-161 RUSODAY SECURITIES LTD — database scrip 028165; De-listed; paid-up capital Rs. 50,000,000; date 1996-04-19. Detail page separately reports 21-Apr-1996, CIN NA, SUSPENDED and non-compliant.
- CSE217-162 S M DYECHEM LTD — database scrip 029038; De-listed; paid-up capital Rs. 490,112,380; date 1993-08-14. Detail page separately reports date 0000-00-00, CIN NA, SUSPENDED/non-compliant and paid-up capital Rs. 4,941,123,800. Large discrepancy retained.
- CSE217-163 S N CORPORATION LTD — scrip 029218; De-listed; paid-up capital Rs. 27,100,000; listing date 1997-02-26.
- CSE217-164 S S K FISCAL SERVICES LTD — database scrip 029172; De-listed; paid-up capital Rs. 31,019,000; date 1995-10-19. Detail page separately reports 21-Oct-1995, CIN NA, SUSPENDED and non-compliant.
- CSE217-165 SAHAS CEMENTS LTD — scrip 029109; De-listed; paid-up capital Rs. 52,967,000; listing date 1995-09-29.
- CSE217-166 SAI TELEVISIONS LTD — scrip 029101; De-listed; paid-up capital Rs. 50,900,300; listing date 1995-09-12.
- CSE217-167 SAKET EXTRUSION LTD — scrip 029110; De-listed; paid-up capital Rs. 31,860,000; listing date 1997-02-26.
- CSE217-168 SAKURA SEIMITSU INDIA LTD — scrip 029111; De-listed; paid-up capital Rs. 59,830,000; listing date 1993-06-01.
- CSE217-169 SANDERSON INDUSTRIES LTD — scrip 029004; De-listed; paid-up capital Rs. 149,901,660; listing date 1986-09-04.
- CSE217-170 SANKARDEV COKE PRODUCTS LTD — scrip 029965; De-listed; paid-up capital Rs. 51,001,000; listing date 1996-09-12.
- CSE217-171 SAROVAR METALLWORKE INDUSTRIES LTD — scrip 029250; De-listed; paid-up capital Rs. 33,990,000; listing date 1994-12-08.
- CSE217-172 SATKAR ELECTRONICS LTD — scrip 029119; De-listed; paid-up capital Rs. 56,619,000; listing date 1994-11-17.
- CSE217-173 SATYAM CEMENT LTD — database scrip 029120; De-listed; paid-up capital Rs. 68,225,000; date 1994-09-10. Detail page separately reports 12-Sep-1994 and CIN NA.
- CSE217-174 SAVITRI OVERSEAS LTD — database scrip 029121; De-listed; paid-up capital Rs. 38,414,000; date 1994-04-14. Detail page separately reports 16-Apr-1994, CIN NA, SUSPENDED and non-compliant.
- CSE217-175 SAWANT FOOD PRODUCTS LTD — database scrip 029122; De-listed; paid-up capital Rs. 61,037,000; date 1997-02-26. Detail page separately reports 28-Feb-1997, CIN NA, SUSPENDED and non-compliant.
- CSE217-176 SCIENTIFIC INSTRUMENT CO LTD — database scrip 029208; De-listed; paid-up capital Rs. 70,171,810; date 1997-02-26. Detail page separately reports 28-Feb-1997, CIN NA, SUSPENDED and non-compliant.
- CSE217-177 SCRUPLES CLOTHING LTD — database scrip 029966; De-listed; paid-up capital Rs. 54,076,000; date 1996-09-02. Detail page separately reports 04-Sep-1996, CIN NA, SUSPENDED and non-compliant.
- CSE217-178 SEARSOLE CHEMICALS LTD — scrip 029269; De-listed; paid-up capital Rs. 16,980,480; listing date 1986-07-18.
- CSE217-179 SHIVANI VANASPATI LTD — database scrip 029195; De-listed; paid-up capital Rs. 73,000,000; date 1996-05-02. Detail page separately reports 04-May-1996, CIN NA, SUSPENDED and non-compliant.
- CSE217-180 SHREE NEELACHAL LABORATORIES LTD — database scrip 029185; De-listed; paid-up capital Rs. 56,927,000; date 1996-02-20. Detail page separately reports 22-Feb-1996, CIN NA, SUSPENDED and non-compliant.
- Sources: CSE database pages https://www.cse-india.com/listi/database/1900 ; /listi/database/1950 ; /listi/database/1971 ; /listi/database/2000 ; /listi/database/2050 ; detail pages /listi/company/1880 ; /listi/company/1900 ; /listi/company/1980 ; /listi/company/2040 ; /listi/company/2060.
- Twenty entries advanced to partial review. Exchange database/detail discrepancies remain visible; no final legal status, security continuity or holder entitlement inferred.
- Queue commit: adeb2456cba5d528551cd80d919da79b94dda91b.


## 15 December 2026 — CSE issuer records 181–200: official database/detail batch

- CSE217-181 SHREE RUBBER INDUSTRIES LTD — scrip 029211; database De-listed; paid-up capital Rs. 63,423,000; date 1996-05-20. Detail page separately reports 22-May-1996, CIN NA, SUSPENDED and non-compliant.
- CSE217-182 SHREE VINDHYA PAPER MILLS LTD — scrip 029797; database De-listed; paid-up capital Rs. 79,472,560; date 1986-04-25. Detail page separately reports CIN NA, SUSPENDED and non-compliant.
- CSE217-183 SHREEJI INDUSTRIES LTD — scrip 029323; database De-listed; paid-up capital Rs. 54,100,000; date 1994-04-19. Detail page separately reports 21-Apr-1994, CIN NA, SUSPENDED and non-compliant.
- CSE217-184 SHRI ISHAR ALLOY STEELS LTD — scrip 029008; database De-listed; paid-up capital Rs. 40,100,000; date 1988-07-11. Detail page separately reports 13-Jul-1988, CIN NA, SUSPENDED and non-compliant.
- CSE217-185 SHRI VARDHMAN OVERSEAS LTD — scrip 029137; database De-listed; paid-up capital Rs. 59,810,000; date 1995-01-20. Detail page separately reports 22-Jan-1995, CIN NA, SUSPENDED and non-compliant.
- CSE217-186 SHUBHAM INDUSTRIES LTD — scrip 029057; database De-listed; paid-up capital Rs. 39,445,000; date 1993-02-04. Detail page separately reports 06-Feb-1993, CIN NA, SUSPENDED and non-compliant.
- CSE217-187 SIDDHARTHA PHARMACHEM LTD — scrip 029477; database De-listed; paid-up capital Rs. 129,271,010; date 1996-12-06. Detail page separately reports 08-Dec-1996, CIN NA, SUSPENDED and non-compliant.
- CSE217-188 SILKON SILK EXPORTS LTD — scrip 029140; De-listed; paid-up capital Rs. 32,395,000; date 1997-02-26.
- CSE217-189 SINGHAL CEMENT LTD — scrip 029141; De-listed; paid-up capital Rs. 31,749,000; date 1993-08-03.
- CSE217-190 SKYLINE NEPC LTD — database De-listed; paid-up capital Rs. 32,342,000; date 1994-11-11. Detail page separately reports 13-Nov-1994, CIN NA, SUSPENDED and non-compliant.
- CSE217-191 SOFTRACK TECHNOLOGY EXPORTS LTD — database De-listed; paid-up capital Rs. 36,000,000; date 1997-02-26. Detail page separately reports 28-Feb-1997, CIN NA, SUSPENDED and non-compliant.
- CSE217-192 SOL PHARMACEUTICALS LTD — scrip 029196; De-listed; paid-up capital Rs. 515,905,960; date 1995-12-07.
- CSE217-193 SOLARSON INDUSTRIES LTD — scrip 029144; De-listed; paid-up capital Rs. 227,400,070; date 1993-11-12.
- CSE217-194 SOMANI SWISS INDUSTRIES LTD — scrip 029077; De-listed; paid-up capital Rs. 688,426,000; date 1993-05-03. CSE detail page reports candidate CIN L65929WB1974PLC029262; independent MCA verification remains outstanding.
- CSE217-195 SRI VASAVI INDUSTRIES LTD. — database De-listed; paid-up capital Rs. 63,080,000; date 1994-08-05. Detail page separately reports 07-Aug-1994, CIN NA, SUSPENDED and non-compliant.
- CSE217-196 STILBENE CHEMICALS LTD — scrip 029575; De-listed; paid-up capital Rs. 220,000,000; date 1994-03-30.
- CSE217-197 SUPPLEMENTARY FOODS INDIA LTD — scrip 029161; De-listed; paid-up capital Rs. 21,390,000; date 1997-02-26.
- CSE217-198 SURAJ SECURITIES And FINANCE LTD — scrip 029076; De-listed; paid-up capital Rs. 30,003,000; date 1994-08-05.
- CSE217-199 SURAJ STONE CORPORATION LTD — scrip 029184; De-listed; paid-up capital Rs. 71,772,000; date 1996-02-23.
- CSE217-200 SURYACHAKRA SEAFOODS LTD — scrip 029079; De-listed; paid-up capital Rs. 83,619,000; date 1997-02-26.
- Sources: CSE database pages https://www.cse-india.com/listi/database/2050 ; /listi/database/2100 ; /listi/database/2150 ; /listi/database/2200 ; /listi/database/2250 ; detail pages /listi/company/2060 ; /listi/company/2080 ; /listi/company/2120 ; /listi/company/2140 ; /listi/company/2160.
- Twenty entries advanced to partial review. The Somani Swiss CIN is a CSE-reported candidate only, pending MCA validation. All other legal identity, security continuity, final legal status and holder entitlement remain open.
- Queue commit: d81a73e673c63217c57901a95bf1629016ef350d.


## 15 December 2026 — CSE issuer records 201–217: final notice-cohort batch

- CSE217-201 SUVARNA AQUA FARM And EXPORTS LTD — scrip 029166; De-listed; paid-up capital Rs. 166,700,000; listing date 1994-03-30.
- CSE217-202 TECHNEST SOLUTIONS LTD — database De-listed; paid-up capital Rs. 34,200,000; database date 1995-11-17. Detail page separately reports 19-Nov-1995, CIN NA, SUSPENDED and non-compliant.
- CSE217-203 TERRYFAB I LTD — database name TERRYFAB I LTD, scrip 030061; De-listed; paid-up capital Rs. 111,000,000; date 1997-02-26. Detail page spells it TERRYFAB (I) LTD, 28-Feb-1997, CIN NA, SUSPENDED/non-compliant.
- CSE217-204 TRIDENT STEELS LTD — scrip 030115; De-listed; paid-up capital Rs. 80,500,000; date 1994-03-30.
- CSE217-205 U P MINERAL PRODUCTS LTD — database De-listed; paid-up capital Rs. 64,500,000; date 1994-01-15. Detail page gives CIN NA, no listing date, SUSPENDED/non-compliant and DSE as other exchange.
- CSE217-206 UNILITE INDUSTRIES LTD — database De-listed; paid-up capital Rs. 38,450,000; date 1992-07-24. Detail page separately reports 26-Jul-1992, CIN NA, SUSPENDED but compliant and DSE/ASE as other exchanges.
- CSE217-207 UNIROLL LEATHER INDIA LTD — database De-listed; paid-up capital Rs. 49,984,000; date 1994-07-09. Detail page separately reports 11-Jul-1994, CIN NA, SUSPENDED/non-compliant and DSE as other exchange.
- CSE217-208 UNITY AGROTECH INDUSTRIES LTD — detail scrip 031035; CIN NA; initial listing 01-Apr-1995; SUSPENDED/non-compliant; paid-up capital Rs. 93,997,000; DSE/ASE other exchanges. 2023 notice includes exact name/scrip; final delisting outcome remains unresolved.
- CSE217-209 V H E L INDUSTRIES LTD — scrip 032009; De-listed; paid-up capital Rs. 85,590,750; date 1997-02-26.
- CSE217-210 VEDVYAS CEMENT LTD — scrip 032046; De-listed; paid-up capital Rs. 63,157,000; date 1995-11-02.
- CSE217-211 VINI METASPIN STEELS LTD — scrip 032162; De-listed; paid-up capital Rs. 123,366,000; date 1997-02-26.
- CSE217-212 VINIYOGA CLOTHEX LTD — scrip 032154; De-listed; paid-up capital Rs. 110,000,000; date 1994-01-24.
- CSE217-213 VISHWAKARMA CEMENTS LTD — scrip 032157; De-listed; paid-up capital Rs. 78,972,000; date 1994-05-06.
- CSE217-214 WESTERN FOODS LTD — database De-listed; paid-up capital Rs. 47,075,000; date 1995-02-09. Detail page separately reports 11-Feb-1995, CIN NA, SUSPENDED/non-compliant and DSE/HSE as other exchanges.
- CSE217-215 WESTERN INDIA SHIPYARD LTD — database De-listed; paid-up capital Rs. 4,535,245,500; date 1995-11-09. Detail page separately reports date 0000-00-00, CIN NA, SUSPENDED/non-compliant, BSE as other exchange and last CSE filing FY 2012-13.
- CSE217-216 WESTON ELECTRONICS LTD — database De-listed; paid-up capital Rs. 31,491,530; date 1997-02-26. Detail page separately reports 12-Feb-1984, ACTIVE and compliant. Material conflict retained.
- CSE217-217 XEDD TELECOM LTD — database De-listed; paid-up capital Rs. 56,000,000; date 1997-02-26. Detail page separately reports 28-Feb-1997, CIN NA, SUSPENDED/non-compliant and DSE/HSE/ASE as other exchanges.
- Sources: CSE database pages https://www.cse-india.com/listi/database/2250 ; /listi/database/2300 ; /listi/database/2400 ; /listi/database/2450 ; /listi/database/2500 ; /listi/database/2550 ; detail pages /listi/company/2300 ; /listi/company/2320 ; /listi/company/2400 ; /listi/company/2420 ; /listi/company/2520 ; /listi/company/2540.
- All 217 entries now have at least an issuer-level review status in the queue, but the remaining 8 entries are still pending because exact-name primary CSE evidence was not located. No CIN, legal succession, security/ISIN continuity, final delisting outcome or investor entitlement has been inferred from notice inclusion or similar names.
- Queue commit: 7db43fadd46d970ca1bbe974bd10cb12d8d0d21a.


## 15 December 2026 — six additional exact CSE database matches; two unresolved

- CSE217-048 EPIC ENZYMES PHARMACEUTICAL And INDST. CHEM. LTD — scrip 015058; database De-listed; paid-up capital Rs. 85,878,990; listing date 1997-02-26. Source https://www.cse-india.com/listi/database/630.
- CSE217-054 GODAVERI CERAMICS LTD — scrip 017077; De-listed; paid-up capital Rs. 45,965,000; listing date 1997-02-26. Source https://www.cse-india.com/listi/database/730.
- CSE217-067 HIND WIRE INDUSTRIES LTD — scrip 018139; De-listed; paid-up capital Rs. 7,500,000; listing date 1997-02-26. Source https://www.cse-india.com/listi/database/820.
- CSE217-068 HINDUSTAN AGRO CHEMICALS LTD — scrip 018063; De-listed; paid-up capital Rs. 78,710,000; listing date 1993-04-05. Source https://www.cse-india.com/listi/database/820.
- CSE217-085 KALINGA CEMENT LTD — scrip 021081; database status Suspended; paid-up capital Rs. 67,968,050; listing date 1995-10-12. Source https://www.cse-india.com/listi/database/1040. The notice includes this issuer, but database status is Suspended; final delisting outcome not inferred.
- CSE217-087 KEDIA DISTILLERIES LTD — scrip 021032; De-listed; paid-up capital Rs. 86,400,000; listing date 1994-06-16. Source https://www.cse-india.com/listi/database/1100.
- Exact-name CSE database matches not confirmed for CSE217-131 OSWAL SPINNING And WEAVING MILLS LTD (scrip 025003) and CSE217-132 PARAKARAM TECHNOFAB LTD (scrip 026044). Both remain pending; 2023 notice alone is not enough to establish an issuer lineage or final status.
- Queue commit: pending combined commit with this log update. Six of eight formerly pending rows now have exact-name CSE database evidence; two remain pending.


## 15 December 2026 — Stage 1 evidence coverage snapshot (not a completion sign-off)

- CSE 2023 Rule 21(2)(b) cohort: 217 rows; 216 partially verified from exact-name official CSE database/detail evidence; 1 remains pending exact CSE issuer evidence (PARAKARAM TECHNOFAB LTD). Partial means exchange-level evidence only, not completed CIN/legal/security lineage. Partial means exchange-level evidence only, not completed CIN/legal/security lineage.
- Annual-report coverage: 350 issuer-year rows; 10 reviewed; 5 marked restricted/login or paid access; 335 not yet checked. Within annual-report IEPF-2/IEPF-4 status fields, 340 rows remain not checked; 5 say no filing verified from annual-report review only; 5 say IEPF provisions not applicable in the report but MCA filing-history verification is still pending.
- IEPF issuer/form index: 140 data rows; all 140 currently state that no issuer-specific original filing has been captured and issuer filing status is not verified. This is a research workqueue, not a list of verified IEPF filings.
- Public issuer disclosure evidence register: 2 data rows; both record annual-report disclosures, with MCA filing history unverified. Investor-wise MCA/IEPFA protected records have not been accessed or copied.
- MCA OGD candidate import: 70-name starter cohort only; sync status remains failed, with no successful sync timestamp. It is not full historical BSE/NSE coverage and candidate matches do not prove CIN/security continuity or entitlement.
- Therefore Stage 1 is not complete. Remaining blockers include the two CSE exact-match gaps; 335 annual-report rows not checked; 5 restricted annual-report rows; 139 unverified IEPF index rows; MCA source sync and identity reconciliation; source URL/content validation; and final responsive/accessibility, privacy and recovery-journey acceptance on the current revision.
- Current queue/log revision before this snapshot: 7db43fadd46d970ca1bbe974bd10cb12d8d0d21a. New snapshot commit follows this entry.


## 15 December 2026 — CSE queue evidence-gate consistency correction

- Re-audited all 217 queue records against the repository evidence-gate unit test. Four CIN values previously captured from CSE detail pages were removed from the `candidate_CIN` field because they remain CSE-reported leads, not independently MCA-verified legal identifiers. Their provenance and discrepancies remain documented in the evidence notes; the queue does not promote them to verified CINs.
- Added explicit “does not establish” language to three CSE database/detail discrepancy notes so each partially verified row states its evidence boundary.
- Validation target: 217 unique CSE research IDs; every partially verified row includes “unresolved”; every row has an evidence-boundary statement; no unverified candidate CIN or ISIN is promoted in the queue.
- This is a data-quality correction, not a claim that legal identity, final delisting or security continuity has been completed.


## 15 December 2026 — OSWAL SPINNING exact CSE profile located

- CSE217-131 OSWAL SPINNING And WEAVING MILLS LTD now partially verified from CSE's official listed-company detail page: scrip 25003; initial listing 27-Jan-1988; trading SUSPENDED; listing-agreement non-compliant; paid-up capital Rs. 144,661,000; CIN shown as NA. The 2023 CSE delisting notice independently lists exact issuer name/scrip at serial 131.
- The detail page is a historical exchange disclosure based on information available to CSE; the notice establishes inclusion in a delisting cohort, not final individual delisting implementation. No CIN, security continuity, successor, ISIN or investor entitlement is inferred.
- Source: https://www.cse-india.com/listi/company/1580 and https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=4.
- One CSE queue entry remains pending exact issuer-level CSE evidence: PARAKARAM TECHNOFAB LTD (scrip 26044). This is not a completed 217/217 legal lineage exercise.


## 15 December 2026 — latest repository validation and coverage correction

- Latest reviewed repository commit: 638c381816fc8c2927084470fc1310e28ab5dcf7.
- Re-counted the current CSV files directly: CSE issuer research queue 217 data rows / 217 unique IDs; annual-report coverage 350 issuer-year rows; IEPF issuer/form index 140 rows.
- Current CSE queue state: 216 partially verified at exchange-evidence level; 1 pending exact issuer record (PARAKARAM TECHNOFAB LTD). A secondary-source current/previous CIN lead was recorded in the pending row's research notes only; candidate_CIN remains blank and no issuer identity was promoted.
- On this exact commit, GitHub site checks completed successfully: 31 Python unit tests passed; HTML/local-link validation passed; 87 responsive page/viewport checks passed across 29 pages at 360px, 390px and 768px; nine recovery-journey functional smoke checks passed; active OCR reset/privacy regression passed.
- GitHub Pages deployment completed successfully and GitLab mirror completed successfully for the same commit.
- These software and deployment checks do not complete the issuer research: 335 annual-report rows remain unchecked, 5 reports are restricted, 140 issuer/form rows remain without verified issuer-specific original filings, MCA sync remains failed/no successful sync timestamp, and legal/security lineage and national coverage remain incomplete.


## 15 December 2026 — latest HEAD validation and deployment confirmation

- Repository HEAD validated: bd4457e8c199e3c107081e803df3a9a319cc3dd9 (documentation/count-correction commit).
- GitHub site-check run 49577370581 completed successfully. The job log confirms 31 Python tests passed; 87 responsive checks passed across 29 pages at 360px, 390px and 768px; nine recovery-journey smoke checks passed; and the active OCR reset/privacy regression passed.
- GitHub Pages deployment run 49577364346 completed successfully for this exact HEAD. The deployment log reports the Pages build version as bd4457e8c199e3c107081e803df3a9a319cc3dd9 and the published URL https://ashubagri.github.io/Varta/.
- GitLab mirror run 49577370560 completed successfully; the mirror log confirms main advanced from 638c381 to bd4457e.
- This confirms software validation and publishing for this revision only. It does not close Stage 1 research coverage: 335 annual-report rows remain not checked, 5 remain restricted, all 140 IEPF issuer/form index rows remain unverified for original issuer-specific filings, MCA OGD sync remains failed, and the Parakaram exact issuer record plus broader legal/security lineage remain unresolved.


## 15 December 2026 — automation run: Stage 1 live repository and official-source audit

### Live default-branch snapshot
Re-fetched the current default-branch commit `ff79623b4a1c2e6f78ec20ec7889c7a7a7749150` and the core CSV registers. CSV row counts below exclude headers.

| Register | Rows | Interpretation |
|---|---:|---|
| Annual-report issuer-period coverage | 350 | Current status distribution remains 10 reviewed, 5 restricted, 335 not yet checked |
| IEPF issuer/form index | 140 | All 140 issuer/form filing histories remain unverified in the register |
| CSE 217 notice research queue | 217 | Notice cohort records; not proof of operative individual delisting or holder entitlement |
| Issuer identity evidence | 94 | Evidence rows, not 94 verified identities |
| Issuer security history | 79 | Identifier/evidence rows, not 79 complete security lineages |
| Issuer verification register | 121 | Mixed verification states; row count is not a verified issuer count |
| Historical listing evidence | 60 | Event/evidence rows; conflicts and gaps remain |

CSV headers were present and row counts were re-read from GitHub. No personal/investor-wise IEPF-4 data was requested, copied or published.

### Release verification on current HEAD
- Site checks run `49588196571`: completed successfully; job `Validate HTML, links and mobile rendering` passed.
- The workflow's reported test coverage on this release includes 31 Python tests, 87 responsive viewport checks (29 pages × 3 widths), nine recovery-journey smoke checks and the OCR reset/privacy regression.
- GitHub Pages deployment run `49588191142`: success for the same HEAD.
- GitLab mirror run `49588196570`: success for the same HEAD.
- Current HEAD at audit start: `ff79623b4a1c2e6f78ec20ec7889c7a7a7749150` (“Fix IEPF disclosure filtering by VARTA ID”).

### Official-source access finding
- MCA OGD RoC-wise Company Master Data resource page: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data . Page reports update 13-Oct-2026, monthly granularity, and explicitly says data is up to 3-Nov-2023. It is not a live/current national company register.
- MCA Corporate Data Management portal company-master page: https://www.mcacdm.nic.in/company-master-details . The public page exposes state and industrial-classification filters, CAPTCHA and Export Data controls. This run did not submit CAPTCHA, automate protected export, or bypass access controls.
- MCA IEPF services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html lists IEPF-2 and IEPF-4 as separate filing services.
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html distinguishes IEPF-2 (unclaimed/unpaid amounts) and IEPF-4 (shares transferred and related unclaimed/unpaid dividend not transferred). A queue entry or annual-report wording is not treated as an original filing or proof of transfer.
- MCA company-name search: https://www.mca.gov.in/content/mca/global/en/mca/fo-llp-services/company-llp-name-search.html provides a public name-search route; search results alone still require issuer-specific reconciliation and are not evidence of share ownership or IEPF transfer.

### Stage 1 decision and remaining work
Stage 1 is NOT complete. The mobile/IEPF loading and filter release checks passed on the current HEAD, but issuer-level evidence gates remain open:
1. 335 annual-report rows remain not checked; 5 restricted rows are not reviewed reports.
2. 140 IEPF-2/IEPF-4 issuer/form histories remain unverified against original issuer-specific filing evidence.
3. The 217 CSE notice cohort requires issuer-by-issuer legal identity, security continuity and operative delisting/exit evidence; notice inclusion is only cohort evidence.
4. The 121 issuer verification rows and 60 historical listing evidence rows contain partial/unresolved/conflicting cases; they are not a national verified-issuer count.
5. MCA OGD's 3-Nov-2023 data cutoff and the CDM portal's CAPTCHA/export controls prevent claiming a complete live bulk reconciliation from these sources. Lawful public-source/manual review remains required.
6. Final public search/filter behavior must continue to be tested against real public pages and representative records; the passing CI smoke tests do not establish full historical-data completeness.

Stage 2–5 remain frozen. No new feature work was started. No evidence status was upgraded merely because a source page or queue row exists.


## 15 December 2026 — one-hour Stage 1 execution sprint: official-source verification

### Work completed in this sprint
This entry records source verification and repository evidence only. It does not claim that the six research workstreams are complete or that bulk datasets were imported.

1. **MCA national company data — access and coverage validated**
   - Official OGD RoC-wise Company Master resource: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data .
   - The catalogue page reports an update date of 13-Oct-2026, monthly granularity, and an explicit underlying data cutoff of 3-Nov-2023. Treat this as a dated historical snapshot, not a live company register.
   - Official MCA CDM company-master page: https://www.mcacdm.nic.in/company-master-details . It exposes State and Industrial Classification filters, CAPTCHA and Export Data controls. No CAPTCHA solving, protected export automation, or bypass was attempted.
   - MCA searchable database terms state that the search databases are not intended for bulk downloads and that unusually high automated access may be denied: https://www.mca.gov.in/content/mca/global/en/foportal/fo-user-registration.html .
   - Outcome: no national raw file acquired in this sprint; national import remains blocked pending a lawful bulk source/export and validated file. Existing 70-row candidate file is not national coverage.

2. **BSE historical delisting/suspension — official archive context strengthened**
   - BSE's FY2019-20 annual report states that 1,108 companies had been delisted up to 31-Mar-2020 after suspension exceeding six months for non-compliance: https://www.bseindia.com/downloads1/BSE_Annual_Report_2019_20.pdf#page=95 .
   - BSE's FY2021-22 annual-report disclosure states 1,112 such companies were delisted from 1-Apr-2016 to 31-Mar-2022: https://www.bseindia.com/downloads1/d09bf381-c639-4aa3-9732-9d510ab8f355.pdf#page=83 .
   - These are exchange-wide historical aggregate counts, not an issuer-level list and not a substitute for individual BSE orders. Existing BSE notice archive and annexure extraction remain partial.
   - Outcome: no issuer status was upgraded from aggregate counts.

3. **NSE delisting/security history — current official registers verified**
   - NSE Delisting of Companies page provides proposed and completed delisted-company XLSX files, voluntary application processing status, and quarterly progress reports; page updated 17-Nov-2026: https://betanseapi.nseindia.com/static/list/list-of-companies-proposed-to-be-delisted .
   - NSE compulsory-delisting notice archive includes the 45th Final Public Notice dated 07-Nov-2026 and historical initial/final notices: https://www.nseindia.in/static/list/public-notice-compulsory-delisting .
   - NSE Delisting Committee order index includes entries through 09-Oct-2026: https://betanseapi.nseindia.com/static/list/orders-of-delisting .
   - NSE company-status portal distinguishes Active, Suspended and Delisted statuses: https://data.nseindia.com/company-status .
   - Outcome: official sources are confirmed, but the XLSX/PDF rows and issuer/security identifiers have not yet been bulk-ingested and reconciled in this sprint.

4. **Issuer name/CIN/ISIN continuity — evidence rules reaffirmed**
   - Existing identity/security registers contain partial evidence and known conflicts (including CIN-prefix and candidate-ISIN conflicts). A similar name or secondary ISIN page is not a continuity bridge.
   - Required bridge remains: exact issuer name + CIN history/effective name-change evidence + exchange security code + primary depository ISIN allocation/cancellation or corporate-action evidence.
   - Outcome: no unresolved identity or ISIN conflict was promoted to verified.

5. **IEPF-2 / IEPF-4 — access classification confirmed**
   - MCA's 2026 Data Framework identifies Corporate Entity and Compliance Master (IEPF-2) as Restricted Access CAT-3 and Share Transaction Details (IEPF-4) as Restricted Access CAT-3; IEPF-4 is described as investor-wise data containing personal identifiers and holding details: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf#page=1 .
   - Public issuer annual reports and issuer-level aggregate disclosures remain the permitted evidence route for VARTA's public index. No investor-wise IEPF-4 records are to be copied or published.
   - Outcome: the 140-row issuer/form research queue remains unverified until original public issuer-specific filing evidence or aggregate issuer disclosures are captured and checked.

6. **350 issuer-year checks — no false completion**
   - Existing issuer-year workqueue has 350 rows. The latest audit recorded 10 reviewed, 5 restricted, and 335 not yet checked.
   - A row is only reviewed when the actual issuer-period report or public disclosure has been opened and relevant IEPF/unclaimed/suspense/RTA statements checked. Search snippets, inaccessible documents, and missing links do not count as review.
   - Outcome: no bulk status upgrade made in this sprint; unresolved/access-blocked cases remain explicit.

### Sprint conclusion
- Official source endpoints and lawful access boundaries were rechecked and documented.
- No national MCA company file, complete BSE/NSE issuer event export, or new original issuer-specific IEPF filing set was obtained in this sprint.
- Stage 1 remains OPEN. This sprint improved the source map and evidence discipline; it did not complete national ingestion or the 350 issuer-year review.
- No investor-wise personal IEPF-4 data was accessed or published. No CAPTCHA or access-control bypass was attempted.

## 15 December 2026 — official MCA access-path recheck

A fresh official-source recheck was performed for Stage 1 using the OGD Company Master catalogue/resource, MCA Corporate Data Management Company Master Details portal, MCA Incorporated or Closed During the Month archive, and MCA Vanishing Companies register.

- OGD Company Master catalogue displays **Updated On 13/10/2026**. Its RoC-wise resource states monthly granularity and explicitly limits the underlying company data to **3 November 2023**. The catalogue update timestamp is not the underlying record coverage date.
- The OGD resource page exposes a preview/download interface and advertises an API, but the API host `api.data.gov.in` timed out from the GitHub Actions Windows runner on 15 December 2026. The existing API secret presence check passed; no successful API response or raw company-master file was received. Therefore no national candidate refresh, raw-file SHA-256, row count, duplicate analysis or CIN reconciliation is claimed from this attempt.
- MCA CDM Company Master Details is publicly reachable and presents state/industry filters plus a CAPTCHA entry control before export. No CAPTCHA was solved or bypassed; no export was captured.
- MCA Incorporated or Closed During the Month archive and Vanishing Companies register pages were reachable, but their live listings returned empty/error states at retrieval. These are access/listing limitations, not evidence that no company records exist.
- The above five source observations were added to `official-data-access-register.csv`. The file was re-fetched after the commit; it contains 23 data rows and 8 columns, and a quote-aware CSV parse found no malformed rows or unclosed quoted fields.
- The official source pages do not provide a raw downloadable file in this run, so raw-file hashes are correctly absent rather than fabricated. No source dataset was imported.

Current repository research registers remain: 350 issuer-year coverage rows; 140 IEPF issuer/form index rows; 217 CSE notice research queue rows. These are work queues, not verified filing or entitlement records. Stage 1 remains open. Stages 2–5 remain frozen.

Official source URLs:
- https://data.gov.in/catalog/company-master-data
- https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
- https://www.mcacdm.nic.in/company-master-details
- https://www.mca.gov.in/content/mca/global/en/data-and-reports/company-llp-info/incorporated-closed-month/archive.html
- https://www.mca.gov.in/content/mca/global/en/data-and-reports/company-llp-info/under-alert/vanishing-companies.html


## 16 December 2026 — official NSE/BSE Stage 1 source expansion

A new official-source research pass expanded the exchange evidence map. No non-Stage-1 feature work was undertaken.

### Official sources added
Five source records were appended to `official-data-access-register.csv` (23 to 28 data rows; eight columns):

1. NSE Company Status portal — public NSE-only active/suspended/delisted status view with search and CSV export. The portal itself states that the data pertains exclusively to NSE Limited. No CSV export was captured in this run, so this is a verified source route, not an imported dataset.
2. NSE Delisting Committee orders index — dated orders, with the current index listing entries through 09-Oct-2026. Individual orders must be retrieved and matched to issuer and security before an issuer record can be promoted.
3. NSE compulsory delisting final public notices — current index lists the 45th notice dated 07-Nov-2026. Notice cohort/effective-date details require issuer-level extraction and must not be treated as CIN/ISIN proof or IEPF transfer proof.
4. NSE delisted-companies download index — advertises an XLSX list of delisted companies, proposed delisting list, voluntary application status and quarterly reports; index says updated 17-Nov-2026. The XLSX itself was not downloaded in this run, so no raw hash, rows or identity matches are claimed.
5. BSE compulsory-delisting procedure — official procedure describes stages from suspension/advisory and show-cause through committee hearing, final public notice and detailed order. This is procedural evidence only, not a company-specific delisting event.

### Important distinction retained
- NSE's public status portal is exchange-scoped; it does not establish BSE or CSE status.
- A proposed-delisting list, suspension, hearing notice, committee index entry and final public notice are separate procedural evidence classes. Do not collapse them into one “delisted” status.
- BSE's published process confirms that final public notice and detailed order occur after earlier procedural stages. The 24-Oct-2026 BSE-hosted notice surfaced in search is an invitation to hearing/proposed compulsory-delisting process, not itself proof that delisting took effect.
- No issuer in the 70-name starter cohort was automatically marked delisted from these general index pages. No name/CIN/ISIN continuity was inferred from name similarity.

### Retrieval and data-batch controls
- Retrieval date: 2026-12-16.
- Source URLs are recorded in the access register.
- No NSE XLSX, BSE bulk dataset or MCA company-master raw file was downloaded in this run. Accordingly raw-file hashes, source-file row counts, coverage range, duplicate checks and identity match totals for those non-downloaded datasets are not applicable/not available, not fabricated.
- Official NSE portal page was reachable, but its dynamic status table remained in “Loading data…” state in text extraction. Treat actual export as pending.
- MCA archive page again returned “No results found / Something went wrong” in text extraction; this is a portal/listing retrieval failure, not proof of no monthly archive records.
- MCA CDM master export continues to display CAPTCHA. No CAPTCHA or access control was bypassed.

### Existing research registers unchanged
- 350 annual-report issuer-year rows: previous audited snapshot 10 reviewed, 5 restricted, 335 not checked.
- 140 IEPF issuer/form index rows: no issuer-specific original filing evidence captured in that register snapshot.
- 217 CSE notice queue rows: queue membership remains a research lead, not issuer identity or final delisting proof.
- No investor-wise IEPF-4 data was collected or published.

### Stage decision
Stage 1 remains OPEN. The new work improves source coverage and procedure classification but does not satisfy national data ingestion, complete BSE/NSE issuer-level event extraction, 350 issuer-year review, or issuer-level IEPF filing evidence requirements. Stages 2–5 remain frozen.


## 16 December 2026 — issuer-level NSE final notice extraction

Reviewed the NSE-hosted corporate filing at https://nsearchives.nseindia.com/corporate/JMA_09122026144637_JMA_PostBuybackPublicAnnouncement.pdf (retrieved 2026-12-16), which embeds an NSE public notice published 09-Dec-2026. The notice states that SecUR Credentials Limited and Suumaya Industries Limited equity shares were compulsorily delisted with effect from 16-Oct-2026 under Regulation 32(5)(a); the fair value field is Nil. Added issuer-level events EVT-0014 and EVT-0015 to `delisting-evidence-register.csv` in commit 8961d139da1a09e61b0e78db4cf6ecf906f26b5c; re-fetched the file and confirmed 10 data rows and both new event IDs.

Evidence is limited to the NSE-hosted notice for issuer name and effective delisting date. CIN, ISIN, former-name continuity, individual order attachment, current company legal status, dissolution and IEPF transfer remain not checked/unresolved. No promoter or other personal addresses from the notice were copied into VARTA. These issuers were not linked to the 70-company SEBI cohort because no identity link was established. No raw source binary was downloaded, so no raw-file hash is claimed. The source URL, retrieval date, notice publication date and operative date are preserved in each event row.

Stage 1 remains open; Stages 2–5 remain frozen.


## 16 December 2026 — NSE Delisting Committee order evidence expanded

Retrieved and read the official NSE Delisting Committee PDFs online (retrieval date 2026-12-16): SecUR Credentials Limited order dated 09-Oct-2026 (https://nsearchives.nseindia.com/web/mediaattachment/2026-10/Delisting_Order-SECURCRED_20261009185414.pdf) and Suumaya Industries Limited order dated 09-Oct-2026 (https://nsearchives.nseindia.com/web/mediaattachment/2026-10/Delisting_Order-_SUULD_20261009185359.pdf). The SecUR order identifies symbol SECURCRED, NSE listing from 13-Nov-2017, SME-to-Main-Board migration effective 17-Oct-2022, trading suspension from 13-Dec-2024 and committee decision to compulsorily delist under Regulation 32(1) read with Rule 21(b). The Suumaya order identifies symbol SUULD, listing from 04-Jun-2018, migration effective 19-Oct-2020, trading suspension from 09-Jun-2025 and the same statutory basis for the committee's delisting decision. The separate NSE-hosted final public notice states that both companies' equity shares were delisted effective 16-Oct-2026 under Regulation 32(5)(a); fair value shown as Nil.

Updated EVT-0014 and EVT-0015 in delisting-evidence-register.csv in commit e338cc0213ddf9eee5298eafc055d6b4531bedad. Re-fetched the register: 11 data rows, both event IDs present, including each order URL and the final notice URL. Committee orders and final notice now corroborate exchange-event history. CIN, ISIN, former-name continuity, current MCA legal status, dissolution and IEPF transfer remain not checked. The PDFs were read through public web rendering, not downloaded as raw binaries; no raw-file hash is claimed. The separate Poddar Housing order URL was exposed in the official NSE index but its PDF could not be retrieved in this run, so no issuer event was added for it.

The official NSE orders index lists all three 09-Oct-2026 committee orders; SecUR and Suumaya documents were readable, while Poddar Housing remained inaccessible to extraction. No investor-wise personal data was copied into VARTA. Stage 1 remains OPEN; Stages 2–5 remain frozen.


## 16 December 2026 — MCA and NSE national-scope benchmarks

Fresh official-source check performed for Stage 1. The MCA homepage reports **22,23,344 active companies as of 30-Nov-2026**. This is a dated aggregate scale indicator only; it is not a downloadable company register and cannot be used as VARTA historical listed-issuer coverage or as a CIN reconciliation denominator. Source: https://www.mca.gov.in/ (retrieved 2026-12-16).

The official NSE Security Information page reports **155 compulsory-delisted companies with shares available for buying/selling on the Dissemination Board**. This is an NSE-scoped aggregate count only. No underlying issuer workbook/rows were downloaded in this run; the count is not 155 verified VARTA issuers and is not proof of any individual entitlement. Source: https://betanseapi.nseindia.com/static/invest/exit-option-for-share-holders-security-information (retrieved 2026-12-16).

The NSE Company Status portal was rechecked. It describes active, suspended and delisted status and explicitly limits its scope to NSE Limited; dynamic table extraction remained at “Loading data…”, so no CSV rows, raw-file hash or identity matches are claimed. Source: https://data.nseindia.com/company-status (retrieved 2026-12-16). The NSE Delisting Committee index lists dated orders through 09-Oct-2026; the separate final compulsory-delisting index lists the 45th final notice dated 07-Nov-2026 and states it was updated 17-Nov-2026. These are source indexes; issuer rows require extraction from each notice/order and matching to security identifiers.

The MCA Corporate Data Management Company Master Details page was rechecked and visibly presents a CAPTCHA control before export. No CAPTCHA was solved or bypassed and no export was obtained. Source: https://www.mcacdm.nic.in/company-master-details.php (retrieved 2026-12-16). The MCA homepage KPI and NSE 155-company aggregate were added as two dated source records to official-data-access-register.csv (28 to 30 rows; eight columns). No raw files were downloaded, so no raw hashes, dataset row counts, duplicate checks or identity matches are claimed for these aggregate sources.

Delivery verification for the preceding HEAD e11afd23bab6c14a0514d437ce958d3339797ceb: site checks run 49650814100 passed; Pages build/deploy run 49650810456 passed; GitLab mirror run 49650813246 passed. The source-register change is a new commit and its own delivery checks are pending. The 350 issuer-year register, 140 IEPF issuer/form index and 217 CSE notice research queue remain distinct research populations; no investor-wise IEPF-4 data was accessed. Stage 1 remains OPEN; Stages 2–5 remain frozen.


## 16 December 2026 — official source register integrity repair

- Re-fetched `data/forgotten-shareholders/official-data-access-register.csv` from the default branch and found two adjacent quoted records concatenated without a record separator: the BSE compulsory-delisting procedure row and the NSE Dissemination Board aggregate benchmark row. This made the source register structurally invalid despite the text appearing present.
- Repaired the missing newline in commit `8e998db0458c8c16df67d3f3ff0b0ceaa09a6081` and re-fetched the file.
- Post-commit quote-aware CSV parser validation: 30 data rows, 8 columns in every row including header; zero malformed rows; zero unclosed quoted fields. Last three records independently parsed as BSE procedure, NSE Dissemination Board aggregate and MCA active-company KPI.
- No source data was added or removed by the repair. No raw dataset was downloaded; no raw-file hash or issuer-level national import is claimed.
- Current official MCA OGD resource page still states data only through 03-Nov-2023 despite catalogue/resource page update 13-Oct-2026. MCA CDM export page exposes a CAPTCHA; no bypass attempted. Source references: https://data.gov.in/catalog/company-master-data ; https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data ; https://www.mcacdm.nic.in/company-master-details .
- The repair commit has triggered fresh site-check, Pages and GitLab workflows. At audit time all were queued; delivery for this commit is pending.
- Stage 1 remains open. The 350 annual-report queue, 140 IEPF issuer/form checks, historical BSE/NSE issuer reconciliation and lawful national MCA issuer-level dataset ingestion remain incomplete or unresolved. Stages 2–5 remain frozen.


## 16 December 2026 — live official source recheck: MCA monthly archive and NSE status/suspension controls

### New source findings (web retrieval on 16-Dec-2026)
- MCA's official “Incorporated Or Closed During The Month” page now exposes downloadable monthly files including Companies and LLPs registered in October 2026 (listed 05-Nov-2026; displayed size 1 MB) and Companies struck off/closed under section 248(2) for September 2026 (listed 05-Oct-2026; displayed size 268 KB). This is a useful lawful public route for bounded monthly incorporation/closure batches. The page's archive header also returned “No results found / Something went wrong” in the same retrieval, so the archive is only partially available. No file was downloaded in this run; no raw hash, imported row count, duplicate check or CIN reconciliation is claimed. Source: https://www.mca.gov.in/content/mca/global/en/data-and-reports/company-llp-info/incorporated-closed-month.html
- MCA CDM company-master page still presents CAPTCHA before export. No bypass or automated solving attempted. Source: https://www.mcacdm.nic.in/company-master-details
- NSE Company Status portal now renders a live public preview. The currently selected “Companies under ASM” view shows 44 records, 10 in the initial page and four pages in total. This is an ASM surveillance category, not a suspended/delisted company dataset; no inference about the other status tabs or national issuer coverage is made. Portal scope is NSE Limited only. No CSV export captured. Source: https://data.nseindia.com/company-status
- NSE issued circular NSE/CML/2026/26 dated 14-Dec-2026 describing an SOP for suspension of trading in listed companies with fundamental issues relating to existence, financial position, performance, ownership and governance. It is procedural evidence only, not an issuer-specific suspension record. Source: https://nsearchives.nseindia.com/web/circular/2026-12/Suspension_of_trading_in_Listed_Companies_20261214185013.pdf
- NSE Delisting Committee index currently lists 09-Oct-2026 orders for SecUR Credentials Limited, Suumaya Industries Limited and Poddar Housing and Development Limited. No new issuer event was added from the index alone; operative orders and final notices must be individually read and matched. Source: https://www.nseindia.in/static/list/orders-of-delisting

### Repository change in this run
- Added the 14-Dec-2026 NSE suspension SOP circular as a separately classified official source in data/forgotten-shareholders/official-data-access-register.csv.
- Commit: df2046f382b54edd7100d7efe2f48fb6b2616714.
- The changed CSV was re-fetched from the default branch; the new record was present. Its CSV record is properly quoted and contains eight fields. The source register now has 31 data rows (previous 30 plus this one).

### Evidence boundaries and next action
- MCA monthly archive discovery does not constitute an imported company-master batch. The next executable data step is to retrieve one listed monthly file from its official download link, preserve the original bytes and SHA-256, inspect headers/coverage/row count, validate CIN uniqueness and reconcile only supported status events. No file bytes were obtained in this run.
- NSE's 44 ASM preview rows are not to be imported as suspended or delisted issuers. Use the relevant explicit status tab and export only after capturing the actual CSV and its source date.
- No changes to the 350 annual-report queue or 140 IEPF issuer/form checks were made; no annual report or issuer-specific IEPF filing evidence was newly reviewed in this run.
- No investor-wise IEPF-4 data accessed or published. No absence-of-record inference made.
- Stage 1 remains open; Stages 2–5 remain frozen.


## 16 December 2026 — MCA STK-7 archive lead added

- Fresh official-source search identified the MCA “List of Companies Struck-Off By RoCs (STK-7) U/S 248(5)” archive. The latest indexed entry is a ROC-C-PACE list for 1,210 companies across 31 states dated 07-Dec-2026; earlier batches are also listed for 30-Nov, 23-Nov, 10-Nov and 03-Nov-2026. Source: https://www.mca.gov.in/content/mca/global/en/data-and-reports/rd-roc-info/companies-struck-roc.html (retrieved 2026-12-16; indexed result).
- The MCA page itself could not be opened by the retrieval service in this run (access error). Therefore no STK-7 file bytes were obtained: raw SHA-256, file row count, CIN uniqueness, duplicate rate and reconciliation count are not available. The 1,210 figure is the archive entry's stated scope, not a verified parsed row count.
- Added the source as a distinct entry in official-data-access-register.csv. Commit: 5ae045600f3bcebf8b4739b5e0c887990b7e794c. Re-fetched the changed CSV; the new final record is present. Register now contains 31 data rows and 8 fields per record (header excluded from row count).
- Evidence boundary: STK-7 under Companies Act section 248(5) is a company strike-off source, not an exchange delisting record. It must not be merged into BSE/NSE delisting status or treated as proof of dissolution appeal outcome, investor entitlement or IEPF transfer. CIN must be matched against authoritative issuer identity evidence before joining.
- No annual-report or issuer-specific IEPF filing review was newly completed in this run. No investor-wise IEPF-4 data accessed. Stage 1 remains OPEN; Stages 2–5 remain frozen.


## 16 December 2026 — MCA strike-off KPI cross-check (aggregate only)

- Rechecked the official MCA homepage and its “Other Key Success Indicators” panel. The homepage reports 4,938 companies struck off during November 2026 and 2,223,344 active companies as of 30-Nov-2026. The separate indicator page shows strike-off processing metrics and must not be confused with issuer-level STK-7 records.
- Sources retrieved 2026-12-16: https://www.mca.gov.in/ and https://www.mca.gov.in/content/mca/global/en/home/other-key-success-indicators.html . The figures are national aggregates only. They contain no company-level CIN rows and cannot be used as a national listed-issuer coverage denominator or evidence of any particular company's strike-off.
- Added one aggregate-only source record to official-data-access-register.csv in commit 33bd6e67a7093bb39dacb0b782987e53c37bfc48. Re-fetched the CSV and confirmed 33 data rows, 8 columns per record, and the new final record present. No raw dataset was downloaded; raw SHA-256, issuer row count, duplicate analysis and identity reconciliation are not applicable/not available.
- Highest-leverage remaining acquisition path is still a lawful downloadable MCA monthly archive batch or a human-completed CAPTCHA export. The MCA Company Master portal exposes CAPTCHA; no bypass attempted. The STK-7 archive search result advertises a 07-Dec-2026 batch of 1,210 companies, but the landing page retrieval fails and the file bytes have not been obtained. This count remains an indexed scope statement, not a parsed row count.
- No annual-report or issuer-specific IEPF filing checks were advanced in this run. Existing research inventories remain unchanged: 350 annual-report periods, 140 IEPF issuer/form checks, and 70 issuer identity records. No investor-wise IEPF-4 data accessed or published. Stage 1 remains OPEN; Stages 2–5 remain frozen.


## 16 December 2026 — hourly MCA sync runner recovery attempt

- Inspected failed scheduled run 49730922932 and runner logs. The API-key presence check passed. The Windows hosted runner resolved official OGD hostnames but outbound TCP/TLS connections to port 443 were actively refused; the authenticated preflight failed before company-master queries. This is a runner/network-path failure, not evidence that the API key is invalid or the OGD resource is unavailable.
- Changed `.github/workflows/ogd-company-master-sync.yml` from `windows-latest` to `ubuntu-latest` to test a different hosted-runner network path. The workflow still runs hourly (cron minute 17 UTC / minute 47 India time) and retains secret handling and validation controls.
- Commit: 8c8e8bedb6c825746a41651eb80240a4263630bd. GitLab mirror completed successfully. Push-triggered MCA sync run 49742039127 started; at the time of this entry it had passed checkout, Python setup, importer validation, secret-presence check and host diagnostics; authenticated OGD preflight was still running. No successful refresh is claimed.
- Enabled the hourly VARTA Project Sprint automation to perform substantive research batches, commit verified changes and provide hourly deltas plus a rolling 24-hour consolidated report. This schedule does not guarantee external source access.
- Candidate inventory remains 70 rows (1 exact-name, 34 alias, 35 no-match). Annual-report queue remains 350 periods (10 reviewed, 5 access-restricted, 335 not yet checked); IEPF issuer/form index remains 140 rows. These are not completion counts.
- Next action: inspect run 49742039127; if Ubuntu connectivity also fails, use the lawful OGD catalogue download/manual import route and preserve provenance. Continue issuer identity and exchange evidence research in parallel.


## 16 December 2026 — substantive execution and exchange evidence batch

### MCA company-master pipeline
- Retested the Ubuntu runner change. The GitHub Actions run [49742739801](https://github.com/ashubagri/Varta/actions/runs/49742739801) failed at the OGD connectivity preflight: DNS resolution succeeded, but the API host connection was refused / no route to host. The configured API secret presence check passed; the importer was skipped. No fresh company-master rows, dataset vintage or raw file hash were obtained.
- Repaired the workflow's non-fast-forward status-write race by adding `git pull --rebase origin main` before both candidate and status pushes. In the retest, the sync correctly recorded failure and the status-manifest push succeeded after rebase. This fixes the observed commit race, not the independent OGD network block.
- The official OGD resource says underlying company data is only through 03-Nov-2023; catalogue update date is not data vintage. Do not call it a current national snapshot.

### Primary NSE issuer events added
Four NSE compulsory delisting events were added to `delisting-evidence-register.csv`, and the matching rows in `nse-delisting-committee-order-index.csv` were upgraded with issuer-specific circular/order references:
1. Poddar Housing and Development Limited — NSE symbol PODDARHOUS, ISIN INE888B01018, operative date 16-Oct-2026; later moved to NSE Dissemination Board effective 20-Nov-2026.
2. Varanium Cloud Limited — NSE symbol CLOUD, operative date 22-Apr-2026; moved to NSE Dissemination Board effective 22-May-2026. CIN/ISIN linkage remains unresolved in this evidence batch.
3. Penta Gold Limited — NSE symbol PENTAGOLD, ISIN INE175Y01012, operative date 25-Jul-2025; NSE final public notice publishes fair value ₹18.19/share.
4. S.S. Infrastructure Development Consultants Limited — NSE symbol SSINFRA, ISIN INE182Z01015, operative date 25-Jul-2025; NSE final public notice publishes fair value ₹33.50/share.
Fair values are exchange-published exit valuations, not evidence of payment to any particular holder. No investor personal data was copied. The Varanium order index date (23-Mar-2026) versus PDF filename date (16-Apr-2026) remains explicitly flagged.

### Additional official sources
- Added NSE's Delisting Committee orders index, MSEI's official 30-Sep-2026 delisted-companies XLSX download URL, and SEBI Annual Report 2025-26 Table 4.8 to the official data access register.
- SEBI aggregate FY2025-26 delisting totals: BSE 60, NSE 13, MSEI 8. These are aggregate benchmark counts, not issuer rows.
- MSEI workbook URL is captured, but binary download failed in this run; no raw file, hash or row count is claimed.

### Current measurable queues
- Delisting evidence register: 17 event rows total, four newly added primary NSE issuer events; older rows include provisional, partial and index-only records.
- NSE Delisting Committee order index: 30 issuer rows, four upgraded with operative issuer-level evidence.
- Annual-report queue: 350 periods — 10 reviewed, 5 restricted, 335 not yet checked.
- IEPF issuer/form index: 140 rows — all remain unverified for original issuer-specific filing evidence.
- Starter cohort: 70 names; previous matching review remains 1 exact-name candidate, 34 alias candidates, 35 unresolved no-match candidates. No cohort identity is fully verified merely by a candidate match.

### Commits
- `836fa77cde7e63bd260d31e01fb2374d04afa41d` — four NSE delisting events.
- `1dbeb1515f684c775aeba319543d6424ff412d15` — corrected S.S. Infrastructure order reference.
- `1f5160797cf966e789c3da4c0033d21973417528` — official source register additions.
- `e4e985638bebeb1fdb1664a7aadeb94d0560aed3` — NSE order-index upgrades.
- `8b014505cbc7e6c627b1cf5aefce9b4f79678fe0` — execution delta.

### Remaining blockers
National MCA company-master acquisition, complete historical BSE/NSE/CSE security universe, CIN/name/ISIN continuity for the 70-company cohort, 335 annual-report periods, 140 IEPF issuer/form checks, and end-to-end product acceptance testing remain incomplete. No claim of project completion is made.


### Further NSE issuer events and public release — 16 December 2026
- Added Jindal Cotex Limited: NSE compulsory delisting effective 11-Nov-2024 (symbol JINDCOT), supported by NSE Delisting Committee order, NSE CML64876 and MSEI suspension circular; NSE CML67280 records later movement to the NSE Dissemination Board effective 03-Apr-2025.
- Added Soni Soya Products Limited: NSE compulsory delisting effective 05-Jul-2024 (symbol SONISOYA), supported by NSE Delisting Committee order and NSE 34th Final Public Notice; published fair value ₹24.91/share. NSE CML63287 is the dissemination-board circular reference; direct archive retrieval was not independently completed in this run.
- The six issuer events now covered in this session are Poddar Housing, Varanium Cloud, Penta Gold, S.S. Infrastructure, Jindal Cotex and Soni Soya. These are NSE-specific events; parallel BSE listings, where any, must be separately reconciled.
- Published the six-event sample and links to the issuer-level event register, NSE order index and official-source register on `forgotten-shareholders.html`.
- Added automated tests for delisting event IDs, source links, caveats, six operative dates/symbols and public-page caveats. Final site-check result is pending at the time of this log addition.
- Current counts: delisting evidence register 19 rows; NSE committee index 30 rows, six upgraded; annual-report queue 350 (10 reviewed, 5 restricted, 335 not checked); IEPF index 140 (all issuer-specific filing checks unverified).


### Provenance correction
The Soni Soya event is supported for the 05-Jul-2024 delisting date and ₹24.91/share fair value by the primary NSE Delisting Committee order and NSE 34th Final Public Notice. The CML63287 Dissemination Board reference (reported move date 12-Aug-2024) was found through a secondary reproduction; the direct NSE archive PDF was not independently retrieved. The issuer register and NSE order-index row now explicitly distinguish this secondary lead from the primary delisting evidence. The public page links only the primary order/final notice for Soni Soya.


## Major BSE evidence batch ingested — 16 December 2026

### 134 new BSE issuer events added
Imported primary-notice rows from existing BSE source batches into the unified `delisting-evidence-register.csv`:
- 55 BSE events from notice 20170821-27, effective 23-Aug-2017. The notice states these issuers had previously been compulsorily delisted by NSE and were then delisted from BSE.
- 72 additional BSE events from notice 20231121-33, effective 23-Nov-2023. The source batch contains 73 issuers; Naisargik Agritech (scrip 531365) was already represented in the main register and was not duplicated.
- Five BSE 2018 status reversals: prior delisting rescinded and status changed to suspended effective 12-Oct-2018.
- Two BSE 2026 compulsory delistings effective 09-Sep-2026: Niwas Spinning Mills (521009) and White Organic Retail (542667).

### Validated register counts
- Unified delisting evidence register: **153 event records**, all with 11 columns, 153 unique event IDs, and HTTPS source URLs.
- Exchange split: BSE 140, NSE 10, Calcutta Stock Exchange 2, Delhi Stock Exchange 1.
- The 2017 BSE batch contains 55 notice-level issuer events; the 2023 BSE batch contains 73 including the one pre-existing Naisargik record; five 2018 BSE rescissions are retained as status corrections, not final delistings.
- Naisargik's 2023 BSE event appears once in the unified register. A row-presence test guards against duplication.
- Added the BSE 2017, BSE 2023, BSE 2018 status-correction and BSE 2026 notice sources to the official source register.
- Updated the public Forgotten Shareholders page to link the 153-record unified register and the 55/73 issuer batch files.
- Added automated tests for 153-row count, unique IDs, 55/73 BSE batch totals, five status reversals and the no-duplicate Naisargik event.

### Remaining limitations
These are notice-level exchange events, not complete legal/security histories. CIN and ISIN continuity, current MCA status, later restoration, exit-offer value/payment, liquidation and IEPF transfer must be checked separately. A 2018 rescission means the earlier delisting cannot be treated as final without checking later events. The 2017 batch source notes starred companies under liquidation, but the VARTA source CSV does not individually encode those flags; no issuer-specific liquidation status is inferred.

### New commits
- `6b3b455910bfb75d739af657e1443c8b54e0f322` — 134 BSE event records imported.
- `ef4ca4dd01f39615941589eb0027fadd21054dbb` — four BSE official source records added.
- `cafdbac721fef3556278602256de39d235f761ea` — research README updated.
- `3af6e3154e1739cbae4d33bd07e12eb036fd6914` — public page links to complete event register and BSE batches.
- `2af8a92be1244a7e7294eb7fa777a84bb9fb59f2` — BSE batch and status-reversal tests added.


### Searchable public exchange-event tool
- Added `exchange-event-search.html`, a browser-side search over the 153-row delisting/status-correction register.
- Search supports issuer name, scrip code/evidence text, event date and exchange filter (BSE, NSE, Calcutta Stock Exchange, Delhi Stock Exchange).
- The page loads the public CSV directly, checks the expected 153-row dataset, renders using DOM text nodes (no `innerHTML`), and fails closed with a data-load message rather than inventing no-match results.
- Linked the search tool from the main Forgotten Shareholders page.
- Added automated tests for dataset count, exchange filters, safe text rendering, and the main-page link.
- Commits: `f2e7ac5ec9fbf30b7c8a833d2a8d71c972a835f6` (new search page), `8b9059cba05c36bace2fe029062b536c75697fbe` (main-page link), `8c56bd6a6fb5baca3e53a92120204dbd49082c2d` (tests).


### SEBI 1999 cohort issuer upgrade — Naisargik Agritech (India) Limited
- Matched VFS-0041 to BSE notice 20231121-33, row 44: Naisargik Agritech India Ltd., BSE scrip 531365, compulsory delisting effective 23-Nov-2023.
- Upgraded `company-history-events.csv` event EVT-0008 from provisional secondary lead to Verified primary BSE notice evidence.
- Updated `issuer-security-history.csv` SEC-0013 to store the verified BSE scrip code 531365 only. Removed the secondary ISIN value from the identifier field; the conflict between SEBI directory INE425001018 and secondary market data INE360M01015 remains explicitly unresolved.
- Updated VFS-0041 in `issuer-verification-register.csv`: one verified history event; BSE delisting effective 23-Nov-2023; later BSE status and current legal status not established.
- Updated the public Naisargik issuer page with the primary BSE notice and retained the ISIN caveat.
- Added an automated regression test that prevents the unresolved ISIN from being promoted while the BSE event is verified.
- Commits: `0c618c24b5789f5842718accdec6d3cc157ce0cb` (event), `b1326b1f8562ad4dc95e2d4388dbe82f2e6411f6` (security), `ae5d229d00aaba6a5d4c725ec9a8eb5fd73f1e42` (issuer verification), `8eb174e30d241e5a72f1dd6a4240bdafb84f90ad` (public profile), `835f65d96104891da45b5d21b06268916f5ce890` (regression test).


## VARTA monetisation launch preparation — 16 December 2026

### Public commercial pages and lead path updated
- Updated `partner.html` with three scoped earning paths: the proposed ₹7,500 Knowledge Brief pilot; quote-after-feasibility historical Issuer History Dossier; and quote-after-scope Corporate-action Reconstruction. Added VARTA Awakening video-script, series and clearly disclosed sponsorship enquiry options.
- Published `sample-issuer-history-report.html` based on the ACME Spinners sample. It shows primary-source evidence and clearly leaves BSE/NSE security continuity, ISIN, delisting, RTA, IEPF and individual entitlement unresolved where not established.
- Added a professional research enquiry path from the homepage and Forgotten Shareholders page. Basic public investor education and official IEPFA/MCA routes remain free.
- Published `commercial-disclosure.html` covering paid research, sponsorship, future advertising/affiliate links, editorial independence and privacy.
- Added links to commercial services and disclosure from homepage, About, Privacy and Forgotten Shareholders pages; added the sample and disclosure URLs to `sitemap.xml`.
- Updated `GROWTH_PLAN.md`, the commercial pilot description and outreach drafts. No prospect outreach has been sent.

### Analytics and privacy change
- Reworked `analytics.js`: optional Google Analytics 4 and the first-party page counter are now denied by default on pages loading this script; they start only after an explicit visitor acceptance. Visitors can reject optional analytics or reopen the choice from the Privacy page. Advertising storage and personalisation signals remain denied.
- Updated `privacy.html` to describe the GA4 measurement, first-party page/referrer counter, consent choice and current absence of AdSense/affiliate code in the repository.
- This is a basic site-level consent control, not a certification of legal compliance in every jurisdiction. Pages that do not load `analytics.js` are not covered by this specific control; other third-party widgets such as Google Translate have separate provider requests.

### Commercial status — honest baseline
- The ₹7,500 Knowledge Brief is a proposed introductory pilot price already shown on the site; it is not evidence of a paying customer or validated recurring demand.
- Historical issuer dossiers and corporate-action research are quote-after-scope only. No standard fee is advertised before source feasibility and effort are checked.
- Current public enquiry route is the LinkedIn profile linked from the Work with VARTA page.
- No email address, merchant/payment-provider account, payment link, UPI/bank details, online checkout, AdSense publisher code or affiliate integration is configured in the repository. No such credentials or payment details have been invented or published.
- Discovery interviews: 0 confirmed; paying customers: 0; revenue recorded: ₹0; prospect outreach: not sent.
- The site cannot automatically collect payment until the owner configures a legitimate payment provider/account and supplies the provider's approved payment link or integration. This is not something a static GitHub Pages code change can create.
- AdSense status is unknown and cannot be read from the repository. Google requires original/high-quality content, clear navigation, site access and policy compliance; approval is Google's decision.
- YouTube Partner Program status is unknown because YouTube Studio > Earn is not accessible from this repository. The internal monetisation checklist records the official current eligibility routes and thresholds.

### Files added or updated
- Added `sample-issuer-history-report.html`.
- Added `commercial-disclosure.html`.
- Added `data/monetization-launch-checklist.md`.
- Added `tools/test_monetisation_launch.py`.
- Updated `partner.html`, `index.html`, `forgotten-shareholders.html`, `about.html`, `privacy.html`, `analytics.js`, `sitemap.xml`, `GROWTH_PLAN.md`, commercial pilot description and outreach drafts.
- Latest code commit at time of this entry: `bc5c16434e396d1b55a355231fb1a30068722480` (monetisation regression tests).

### Validation state
GitHub Actions site-check run `49746243306` and Pages deployment run `49746241074` were queued when this note was written. The latest changes must not be called deployed or test-passed until those runs complete successfully.

## 16 December 2026 — primary NSE delisting chronology verified for Suumaya Industries and SecUR Credentials

### Research completed
- Retrieved and reviewed the primary NSE Delisting Committee orders for Suumaya Industries Limited (symbol SUULD) and SecUR Credentials Limited (symbol SECURCRED), both dated 09-Oct-2026.
- Suumaya: NSE order records SME listing effective 04-Jun-2018, Main Board migration effective 19-Oct-2020, trading suspension effective 09-Jun-2025, and committee direction for compulsory delisting. NSE circular CML76832 sets delisting effective 16-Oct-2026.
- SecUR Credentials: NSE order records SME listing effective 13-Nov-2017, Main Board migration effective 17-Oct-2022, trading suspension effective 13-Dec-2024, and committee direction for compulsory delisting. NSE circular CML76832 sets delisting effective 16-Oct-2026.
- NSE final public notice dated 09-Dec-2026 lists fair value as Nil for both issuers. This is recorded as the published valuation field only; it is not evidence of payment, zero shareholder rights, or no entitlement.
- Added two issuer-level records (VFS-0122 and VFS-0123), two delisting events (EVT-0158 and EVT-0159), and two NSE-symbol security-history records (SEC-0080 and SEC-0081). Primary NSE order, circular and final-public-notice URLs are preserved.
- CIN, BSE cross-listing, ISIN, depository lifecycle, current RTA, exit-offer/payment and IEPF status remain unresolved. No personal shareholder or promoter data was copied.

### Files changed
- `delisting-evidence-register.csv` — EVT-0158 and EVT-0159.
- `issuer-verification-register.csv` — VFS-0122 and VFS-0123; no CIN guessed.
- `issuer-identity-evidence.csv` — two primary NSE evidence rows.
- `issuer-security-history.csv` — SEC-0080 and SEC-0081.
- `nse-delisting-committee-order-index.csv` — two 09-Oct-2026 committee-order index leads added in the preceding commit.

### Source limitations and next checks
- NSE records prove the NSE issuer/symbol chronology and delisting date, not a full legal-entity or cross-exchange identity graph.
- Retrieve original MCA CIN/name history, BSE security-master/cross-listing evidence, NSDL/CDSL ISIN history and the current issuer/RTA service route for both issuers.
- Verify the exit-offer process and actual payment status from primary evidence; do not infer individual payment or IEPF transfer from the NSE Nil fair-value field.
- The national issuer dataset, 350 annual-report checks and 140 IEPF issuer/form checks remain incomplete; this two-issuer batch does not change those completion totals.


## CI repair — exchange evidence register count synchronisation — 16 December 2026
- Inspected failed VARTA site-check run [49759012026](https://github.com/ashubagri/Varta/actions/runs/49759012026) for commit 59885a8898c49b3f023ad01322e61cc7be8218d3.
- Exact failure: `test_bse_delisting_batches_and_status_reversals_have_expected_counts` expected 153 rows but the unified CSV now contains 155 rows. The two additional rows are EVT-0158 Suumaya Industries Limited and EVT-0159 SecUR Credentials Limited, supported by primary NSE orders, circular CML76832 and final public notice dated 09-Dec-2026.
- The public search page also hard-coded 153, so it would reject the now-valid 155-row register. Updated the test and browser-side record-count guard and page description together; BSE batch expectations (55 and 73) and five rescissions remain unchanged.
- Current CSV count checked from the live file: 155 data records; the two latest IDs are EVT-0158 and EVT-0159. No event was added or removed in this repair.
- Relevant validation: GitHub Actions site checks failed before HTML/mobile tests, at the Python unit-test step. The repaired commit must pass the same CI workflow before this is considered resolved. Pages deployment is only accepted after its workflow succeeds and live URLs are checked.
- The latest prior Pages deployment for commit 59885a8898c49b3f023ad01322e61cc7be8218d3 succeeded (run 49759010268); GitLab mirror also succeeded (run 49759012046). The site-check failure is specifically the stale 153-row assertion, not a deployment failure.

- Follow-up CI diagnosis for repair commit `e838dd963d870652d9123f6a3ee8613c0b49a9d4`: Python test expected the updated 155-row guard but the HTML runtime still contained `records.length!==153`. Corrected the remaining literal in the browser page. This is a second stale count reference, not a data defect. Re-run site checks before considering the repair complete.

## 16 December 2026 — Suumaya CIN and SecUR dual-exchange identity crosswalk advanced

- Suumaya Industries Limited: issuer-filed FY2022-23 Form MGT-7 identifies CIN L46411MH2011PLC220879, incorporation 11-Aug-2011 and confirms shares listed on recognised stock exchange(s) for the filing year. NSE quote/security information identifies ISIN INE591Q01016; the NSE compulsory-delisting event remains effective 16-Oct-2026. Current MCA master/depository confirmation and any BSE cross-listing remain open.
- SecUR Credentials Limited: issuer-originated NSE filing dated 15-Jan-2026 identifies CIN L74110MH2001PLC133050. Issuer intimation dated 14-Oct-2022 confirms migration from NSE Emerge to NSE Main Board and direct BSE Main Board listing effective 17-Oct-2022; issuer EGM notice identifies BSE scrip 543625 and NSE symbol SECURCRED. NSE filing/circular identify ISIN INE195Y01010. BSE final delisting date, current depository status and exit-offer/payment evidence remain open.
- Files updated: issuer-security-history.csv (SEC-0084 to SEC-0086); issuer-verification-register.csv (VFS-0122 and VFS-0123 identity crosswalk); issuer-identity-evidence.csv (primary issuer filing evidence for both issuers); this progress log.
- Source links: https://suumaya.com/wp-content/uploads/2023/11/Annual_Return_MGT-7_FY_2022-23.pdf ; https://nsearchives.nseindia.com/corporate/SECURCRED_17012026161356_Reg_74_5__Discl.pdf ; https://archives.nseindia.com/corporate/SECURCRED_14102022123945_141022SCLMigrationIntimation.pdf ; https://nsearchives.nseindia.com/corporate/SECURCRED_09032023161823_090323SCLEGMNoticewithcovering.pdf
- No holder-level data, personal identifiers or claim submissions were accessed. No payment, legal dissolution, entitlement or completed national coverage is inferred from the issuer/security records.

## 16 December 2026 — SecUR BSE delisting lead and SAT appeal status added; NSE suspension-date conflict flagged

- The official BSE notice PDF URL was located: https://www.bseindia.com/downloads/UploadDocs/Notices/20261202-35/20261202-35.pdf. A secondary circular index identifies it as a BSE compulsory-delisting notice dated 02-Dec-2026 for scrip 543625, reports an effective date of 04-Dec-2026 and transfer to the Dissemination Board. The BSE PDF itself could not be retrieved for independent review in this run; therefore this remains a primary-source lead, not a verified BSE event.
- A secondary reproduction of the issuer's board outcome reports that on 19-Oct-2026 the board approved filing an appeal before the Securities Appellate Tribunal against NSE's 09-Oct-2026 delisting order. Actual SAT filing, case number, interim stay and outcome remain unknown. Board approval is not evidence that an appeal was filed or that delisting was stayed.
- Important chronology conflict: NSE Delisting Committee order says trading was suspended from 13-Dec-2024; separate NSE circular CML67608 dated 17-Apr-2025 says suspension effective 21-Apr-2025. Both records are retained; chronology is explicitly unresolved pending earlier suspension/revocation notices.
- Files updated: delisting-evidence-register.csv (EVT-0159 source/gap notes); issuer-security-history.csv (SEC-0081 clarification and SEC-0087 to SEC-0089); issuer-verification-register.csv (VFS-0123 status/gaps); issuer-identity-evidence.csv (new source/provenance assessment); this progress log.
- Sources: https://www.bseindia.com/downloads/UploadDocs/Notices/20261202-35/20261202-35.pdf ; https://exchangecirculars.com/circulars/bse/2026/bse-2026-12-02-cfd0750f0ca1b550-compulsory-delisting-of-company/ ; https://www.bazaarwatch.com/announcement/227683/secur-credentials-ltd-appeal-to-be-filed-with-securities-appellate-tribunal ; https://nsearchives.nseindia.com/content/circulars/CML67608.pdf ; https://nsearchives.nseindia.com/web/mediaattachment/2026-10/Delisting_Order-SECURCRED_20261009185414.pdf
- No inference is made that an SAT appeal was filed, that any stay exists, or that any shareholder received exit consideration. No personal shareholder information was accessed.


## 16 December 2026 — post-commit CI and Pages verification (automation review)

- Re-inspected live `main`: head remains `a10ab422297e9de780950d10ac5e8c615aa21bbf`; no unreviewed branch movement occurred during this check.
- GitHub Actions for that exact SHA: VARTA site checks run [49772371733](https://github.com/ashubagri/Varta/actions/runs/49772371733) completed **success**; Pages build/deployment run [49772369364](https://github.com/ashubagri/Varta/actions/runs/49772369364) completed **success** (build, report-build-status and deploy jobs all successful); GitLab mirror run [49772371784](https://github.com/ashubagri/Varta/actions/runs/49772371784) completed **success**; CodeQL / Push on main run [49772371708](https://github.com/ashubagri/Varta/actions/runs/49772371708) completed **success**. A separate commit-check run [49772370680](https://github.com/ashubagri/Varta/actions/runs/49772370680) remained in progress at review time and is not represented as passed.
- Re-fetched and counted current public registers: delisting-evidence-register.csv = 155 data rows; company-history-events.csv = 31 data rows. The latter currently contains mixed event_type labels (including reported/provisional labels); the UI's category mapping is a presentation filter, not proof that each security has a complete lifecycle. No event has been added or reclassified in this verification pass.
- Live URL checks attempted for https://ashubagri.github.io/Varta/exchange-event-search.html and https://ashubagri.github.io/Varta/data/forgotten-shareholders/delisting-evidence-register.csv. The web reader returned an internal access error for both; a second direct HTTP attempt failed before connection because DNS resolution was unavailable in the execution environment. Consequently Pages workflow success is verified, but live HTTP content and cache propagation are **not independently verified** in this run.
- No test or data file was changed in this verification pass; the passing site-check workflow is the relevant repository test evidence. No new commit is required for code/data. This progress-log addendum preserves the distinction between successful deployment job and unverified live fetch.
- Next acceptance-critical work remains: normalize the event taxonomy with explicit lifecycle state transitions and evidence gates; resolve the SecUR BSE official PDF retrieval and NSE suspension chronology; obtain lawful MCA CAT-1 export with source hash and retrieval metadata; then continue the 350 issuer-year and 140 issuer/form IEPF reviews. Current national coverage is not complete.

## 16 December 2026 — SecUR suspension chronology corroboration

- Added SEC-0090 to issuer-security-history.csv from BSE notice 20250411-77 dated 11-Apr-2025. The BSE notice text says SecUR Credentials was already under suspension since 13-Dec-2024; it separately lists other named companies for suspension effective 16-Apr-2025. The text is reproduced by PublicNow and the BSE notice-page URL is recorded; the original BSE-hosted document should still be archived directly.
- This corroborates that 13-Dec-2024 was a publicly stated suspension date, but it does not resolve why NSE circular CML67608 dated 17-Apr-2025 states suspension effective 21-Apr-2025. Preserve both source statements and search for prior NSE suspension, revocation or resumption notices. Do not infer a trading resumption or silently overwrite either date.
- Sources: https://www.publicnow.com/view/5EADB52E358069261D932F804B2D5DE8B96D8DE8 ; https://www.bseindia.com/markets/MarketInfo/DispNewNoticesCirculars.aspx?page=20250411-77 ; https://nsearchives.nseindia.com/content/circulars/CML67608.pdf
- This update does not establish that SecUR's SAT appeal was filed, stayed or decided. The 19-Oct-2026 board approval remains distinct from an actual SAT docket/order. BSE's 02-Dec-2026 compulsory-delisting notice is still not independently retrieved from the original PDF URL.
- No shareholder personal data was accessed; no payment or entitlement is inferred.


## 16 December 2026 — exchange status-reversal classification correction

- Re-inspected live history tracker, unit tests, 32-row company-history event register and GitHub Actions for parent commit `0c6aa01168c25fac57ea87f3af409661727d20df`.
- Found a classification defect: labels such as “status reversal from Delisted to Suspended” matched generic delisting/suspension patterns. The UI could therefore conflate a separate exchange status reversal with a delisting or a trading suspension.
- Added a distinct “Exchange status reversal” filter and classifier precedence ahead of delisting/suspension in `company-history-tracker.html`. The explanatory note says Delisted → Suspended does not establish resumed trading.
- Added regression test `test_exchange_status_reversal_is_not_misclassified_as_suspension_or_relisting` in `tools/test_forgotten_shareholders_evidence.py`. No source event was reclassified and no evidence status was promoted.
- Pre-commit checks: all edit anchors present; expected classifier, filter and test strings verified; source data unchanged. CI must run the full Python, HTML/link and browser/mobile suite after push.
- Parent validation: site checks run `49781757817` success; Pages run `49781756417` success (build and deploy); GitLab mirror `49781758063` success. Commit-check `49781757249` remained in progress. Live Pages URLs could not be fetched by the web reader (internal error); deployment success is not live-content verification.
- Files changed: `company-history-tracker.html`, `tools/test_forgotten_shareholders_evidence.py`, this progress log. Company-history register remains 32 rows; no new issuer/security event. Project and national coverage remain incomplete.


## 16 December 2026 — explicit issuer/security continuity in exchange lifecycle display

- Re-inspected live `main` at `a6fdd2cadb31faea7c3fe94fb75e099b7c90363b`, the progress log, event CSV, lifecycle UI and current Actions. Parent commit site checks, Pages deployment, GitLab mirror and commit check all completed successfully (site checks run 49786768022; Pages run 49786765195; mirror 49786767916; commit check 49786767084).
- Found a product gap: lifecycle rows classified relisting/re-admission but did not display whether recorded CIN/ISIN fields support same-issuer/same-security continuity, same issuer with a different security, a different issuer candidate, or unresolved identity.
- Updated `company-history-tracker.html` to load CIN/ISIN before/after for each event and display a conservative continuity assessment. Matching CIN + ISIN is labelled same issuer/same ISIN; matching CIN with changed ISIN is explicitly not treated as same-security continuity; different CIN is only a successor/new-issuer candidate requiring legal mapping; missing identifiers remain unresolved. The UI continues to state that relisting alone does not prove old-holder conversion.
- Added regression test `test_lifecycle_continuity_is_explicit_and_never_infers_successor_entitlement` in `tools/test_forgotten_shareholders_evidence.py`. No event data, evidence status or issuer mapping was changed. Existing company-history event register remains 31 data rows.
- Pre-commit validation: verified exact source anchors, required continuity branches, the event CSV CIN/ISIN headers and test insertion. Full repository test suite and live browser execution are delegated to the triggered Actions run; not represented as locally executed.
- Sources/schema inputs: current issuer-level event register `data/forgotten-shareholders/company-history-events.csv` (31 rows); current event columns `cin_before, cin_after, isin_before, isin_after`. This is a data-display improvement, not primary evidence for any particular issuer.
- Privacy: no investor-level records or personal data accessed. No successor entitlement, legal succession or national completeness inferred.


## 16 December 2026 — exchange lifecycle source-provenance display

- Re-inspected live main at 78dc45bda8b52c66d1743eb5cee0c3edcbcbe6ea, the progress log, exchange lifecycle renderer, company-history event CSV and test suite. Site checks, Pages deployment, GitLab mirror and commit check for that parent all completed successfully (site checks 49798327548; Pages 49798325731; mirror 49798327532; commit check 49798326172).
- Improved lifecycle history rows so the evidence cell displays source authority, source title and page/clause locator alongside verification/evidence class and the source link. Previously the lifecycle view showed the link and evidence class but omitted these provenance fields already present in the event CSV.
- Corrected the initial loading-row colspan from five to seven to match the lifecycle table's seven columns.
- Added regression test test_exchange_lifecycle_history_displays_source_provenance_fields. Event CSV was read-only and remains 31 data rows; no event or evidence status was changed.
- Changed files: company-history-tracker.html; tools/test_forgotten_shareholders_evidence.py; data/forgotten-shareholders/progress-log.md. Pre-commit validation: exact renderer/test anchors found; source CSV header includes source_authority, source_title, source_page_or_clause and source_url; data row count checked at 31.
- The full test suite and live browser rendering must be confirmed by the new Actions run. No investor personal data was accessed. National issuer coverage and all project acceptance criteria remain incomplete.


## 16 December 2026 — MCA dataset access gate clarified

- Re-inspected live main at `8f0349486eed1f973175ed72a28830cd284e400c`, progress log, MCA import runbook and evidence tests. Parent commit site checks, Pages deployment, GitLab mirror and commit check all passed (site checks 49810641917; Pages 49810639112; mirror 49810646651; commit check 49810639802).
- Reviewed the official MCA CDM framework dated 20-Nov-2026: name change (row 20), company conversion/status (22), share-capital alteration (23), strike-off/restoration (50) are CAT-1; merger/arrangement (52), capital reduction (28), buy-back (29) are CAT-2; allotment/shareholding/transfer datasets (24–25, 27) are CAT-3. Framework classifications and catalogue counts do not establish a machine-readable public API or downloadable bulk resource.
- Updated the national import runbook with an explicit resource/schema/licence/pagination/hash gate and privacy exclusions. Added regression test preventing CAT-1 classification being mistaken for a verified API and excluding investor/allottee-level datasets.
- Changed files: `data/forgotten-shareholders/national-issuer-import-runbook.md`, `tools/test_forgotten_shareholders_evidence.py`, this log. No issuer records or coverage statuses changed; no personal data accessed.
- Pre-commit text assertions passed. Full Python/browser test suite remains to be confirmed by Actions after commit.
- Blocker: no public machine-readable resource/schema/sample for the additional MCA CAT-1 datasets established. CAPTCHA not bypassed. OGD RoC-wise resource still states data through 03-Nov-2023 despite catalogue update 13-Oct-2026. National import remains blocked.
- Sources: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf ; https://www.mcacdm.nic.in/company-master-details ; https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data ; https://data.gov.in/catalog/company-master-data


## 16 December 2026 — MCA CDM Company Master row 18 distinguished from OGD snapshot

- Inspected current main commit 330eab05dcdbe43982d22e7cd4e10af00be0f745, import runbook, importer, offline tests, sync-status JSON and latest Actions runs. Site checks 49833968719, Pages 49833964370, GitLab mirror 49833968657 and commit check 49833966247 all completed successfully for that commit.
- Reviewed official MCA CDM framework row 18: Company Master Dataset, MCA-21/e-Governance, Open Access (CAT-1), catalogue volume 5,825,126. The official Company Master Details page presents a CAPTCHA-protected export UI. No public machine-readable endpoint/schema/pagination response was verified; catalogue volume is not an imported or independently counted dataset.
- Updated `data/forgotten-shareholders/national-issuer-import-runbook.md` to distinguish CDM row 18 from the older OGD RoC-wise snapshot (whose resource page says data through 03-Nov-2023). Added a regression test in `tools/test_forgotten_shareholders_evidence.py` to prevent catalogue volume being represented as imported rows and prohibit CAPTCHA bypass.
- Changed files: runbook, test file and this progress log. No issuer, event, annual-report or IEPF rows changed. No investor or personal data accessed.
- Pre-commit validation: source/test insertion anchors and all required assertions checked against fetched repository contents. Python test execution is delegated to the post-commit GitHub Actions run; not yet claimed passing.
- Blocker remains: CDM's machine-readable export contract and a human-authorised export file are not available to this run. The OGD API endpoint remains separately unresolved. No national import claimed.
- Sources: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf (row 18); https://www.mcacdm.nic.in/company-master-details; https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data


## 16 December 2026 — authenticated OGD sync timeout isolated

- Inspected live main at d41b0b62c48722a4fb21002e68f61e5b8b6e709b and failed scheduled sync run 49858374119. Its job log shows api.data.gov.in DNS resolution and TLS succeeded; the unauthenticated diagnostic returned HTTP 400, which confirms the host answered but does not validate the authenticated API request.
- The configured-key request to resource 4dbe5667-7b6b-41d7-82af-211562424d9a timed out while reading the response on all three 45-second attempts. The API key was configured. There is no observed 401/403 rejection. The importer did not start and no rows were received.
- The workflow wrote status=failed, but its public status JSON did not retain the failing stage or diagnostic. Existing candidate file remains 70 rows; these are unresolved name candidates, not verified identities. No issuer or event records changed.
- A proposed workflow repair to retain preflight failure stage/detail and gate the importer on successful authenticated preflight passed in-memory string assertions, but the GitHub API write operation failed before any ref update. No code change or commit is claimed in this entry.
- Next repair: add safe PRELIGHT_OUTCOME/PREFLIGHT_DETAIL outputs to the named preflight step, persist failure_stage/failure_detail in ogd-sync-status.json, and add a regression test. Keep the API key out of logs and manifest. OGD national import remains blocked.
- Evidence: https://github.com/ashubagri/Varta/actions/runs/49858374119 ; official MCA CDM export page https://www.mcacdm.nic.in/company-master-details ; MCA searchable database acceptable-use notice https://www.mca.gov.in/content/mca/global/en/fo-user-registration.html .
- Privacy: no investor-level or personal data accessed.


## 17 December 2026 — OGD preflight gating and failure-stage manifest repair

- Inspected live main commit 965d45bedd6d7e841b3a29642d251633483bd6a7, the MCA OGD sync workflow, importer, evidence tests and import runbook. Confirmed the workflow previously ran the importer whenever the secret existed, even if the authenticated preflight had failed; the manifest only stored a generic failed status.
- Updated .github/workflows/ogd-company-master-sync.yml: named the authenticated connectivity step `preflight`, set `continue-on-error: true` so the always-run manifest can record the failure, and gated importer execution on `steps.preflight.outcome == 'success'`. The manifest now records safe `failure_stage`, `failure_detail`, `preflight_outcome` and `import_outcome` fields, distinguishes missing secret / preflight failure / importer failure / success, and never includes the API key or query string.
- Commit: b2a580d93229923c1568966f4b20aa9120cb5f78. Re-fetched workflow from main; verified the preflight gate and failure-stage fields are present. No candidate records or issuer identities were changed.
- Validation limitation: the GitHub connector returned no workflow runs for the new commit at the time of inspection. YAML parsing, the Python regression suite and post-change scheduled/manual sync result have not yet been confirmed. Do not treat this commit as CI-validated or the import as restored.
- Source evidence: failed run diagnostic https://github.com/ashubagri/Varta/actions/runs/49858374119 ; official OGD catalogue https://data.gov.in/catalog/company-master-data ; official RoC-wise resource https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data ; official MCA CDM export UI https://www.mcacdm.nic.in/company-master-details . The OGD resource page reports data only through 03-Nov-2023, despite catalogue update 13-Oct-2026.
- Remaining blocker: authenticated OGD response timeout and no current successful import. Existing 70 rows remain unresolved candidates, not verified issuer identities. No CAPTCHA bypass, restricted dataset, shareholder/allottee data or investor personal data was accessed.


## 17 December 2026 — MCA sync conclusion now reflects failed preflight

- Re-inspected live main, the OGD sync workflow, public status manifest and Actions run 49885651019.
- Found that the authenticated preflight was correctly recorded as failure and the importer skipped, but continue-on-error: true caused the overall sync job to conclude success. The manifest said preflight_failed while the Actions check was green: a misleading health signal.
- Added a final failure gate after the always-run status-manifest commit. When the API key is configured but preflight or import did not succeed, the workflow exits non-zero only after publishing the redacted diagnostic manifest. Missing-secret handling remains a separate explicit failure.
- Added regression test test_mca_sync_run_fails_after_recording_preflight_or_import_failure to verify the final gate follows the manifest commit and checks both preflight and import outcomes.
- Files changed: .github/workflows/ogd-company-master-sync.yml, tools/test_forgotten_shareholders_evidence.py, and this progress log. No issuer candidate, event, IEPF or annual-report data rows changed. Existing candidate file remains 70 unresolved names.
- Validation: workflow structure and test assertions inspected against fetched files. Full Python suite, YAML validation and a new Actions run remain pending. The previous run 49885651019 completed green despite a failed preflight; the next run must show a failed conclusion when the authenticated request fails.
- Official workflow semantics: GitHub documents that continue-on-error prevents a step failure from failing its job, and later steps can use steps.<id>.outcome to inspect the underlying result. Sources: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax and https://docs.github.com/en/actions/reference/workflows-and-actions/expressions.
- Privacy and source controls unchanged: API key and query string are not written to the manifest; no CAPTCHA bypass or investor-level data access.


## 17 December 2026 — repair malformed MCA workflow shell blocks and gate ordering

- Re-inspected live main at 3c46210506c90153535c5cd0ede00c8d743ac9d5, including the actual workflow, regression tests and progress log. The previous change was not syntactically valid: the candidate-commit shell conditional lacked its closing `fi`, while the final failure-gate block contained a stray `fi` after `exit 1`. In addition, the failure gate appeared before the always-run status-manifest writer, contradicting the test and risking loss of diagnostics.
- Corrected `.github/workflows/ogd-company-master-sync.yml`: closed the candidate-commit conditional; removed the stray terminator from the failure gate; moved the failure gate after the status-manifest commit so preflight/import outcomes are recorded before the job fails.
- Extended `tools/test_forgotten_shareholders_evidence.py` with a regression check for shell-block closure, absence of the stray terminator, and final failure-gate ordering. Existing test also checks preflight/import outcome conditions.
- Files changed: workflow (one file), evidence tests (one test added), progress log (one entry). No issuer, security, annual-report or IEPF data rows changed.
- Pre-commit validation: exact structural assertions against the complete proposed workflow passed in-memory; no credentials or query strings are included. GitHub Actions YAML/shell execution and full Python suite still require the new commit's CI run.
- Current main before this repair: 3c46210506c90153535c5cd0ede00c8d743ac9d5; base tree: 73bf5b0c584dee35e89fce7fda4ea0cdf42b4900. Next verification must inspect Actions runs for the new SHA and the published Pages URLs.
- Source/evidence: live workflow at https://github.com/ashubagri/Varta/blob/main/.github/workflows/ogd-company-master-sync.yml ; GitHub Actions workflow syntax and expressions documentation https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax and https://docs.github.com/en/actions/reference/workflows-and-actions/expressions .
- Privacy: no shareholder-level records or personal data accessed. National MCA import remains blocked; 70 candidate names remain unverified.


## 17 December 2026 — regression-test correction from live CI failure

- GitHub Actions site-check run 49911314363 executed 61 Python tests and exposed one defect in the new regression test, not in the repaired workflow: the assertion searched for literal backslash-n characters rather than actual line breaks.
- Corrected the test literals so they assert the real shell block boundary (the candidate commit's closing `fi`) and the absence of the stray terminator after `exit 1`.
- Workflow repair itself is present on main at 03bd76217f3163a652d2a472e14423cb04e7634b. The failure-gate is now after the always-run manifest writer; the candidate commit shell conditional is closed.
- Files changed in this follow-up: `tools/test_forgotten_shareholders_evidence.py` (two assertion literals) and this progress log. No data records changed.
- Evidence: site-check run https://github.com/ashubagri/Varta/actions/runs/49911314363 ; failing test was `test_mca_sync_shell_blocks_are_closed_and_failure_gate_is_last`, with assertion at line 559. The run reported 61 tests, 1 failure.
- Validation: failure diagnosis is from the actual job log. Corrected assertions are checked against the exact source strings in memory; the full suite must be rerun on the resulting commit. Pages build stage passed on 03bd762, but deployment had not completed when recorded; live Pages URLs remain inaccessible to the current fetcher.
- MCA sync run 49911314305 was still in progress at inspection; do not claim an API import or workflow pass until its final conclusion and manifest are checked.
- Privacy: no investor-level information accessed; no credentials or authenticated URL values recorded.


## 17 December 2026 — IEPF-2/IEPF-4 restricted-data boundary made explicit

- Re-inspected live main at c6f6c9f777e09ce70347cfd7f1e1f97287976374, the progress log, MCA import runbook, Python evidence tests, current sync manifest and Actions run/job records.
- The latest MCA sync run 49911314305 completed with failure as intended: authenticated preflight failed, importer was skipped, redacted manifest commit succeeded, and the final failure gate failed the job. Manifest reports 70 candidate rows, no successful sync timestamp and unknown source vintage. This confirms failure signalling works; it does not repair the upstream OGD response timeout.
- The latest main commit c6f6c9f is an automated status-manifest commit. Pages deployment for that commit (run 49911873716) completed successfully. The site-check run for code commit cb09cdc (49911425763) completed successfully; its prior run 03bd762 (49911314363) failed one of 61 tests before the assertion correction. Current web retrieval of the live tracker and manifest returned internal errors, so live HTTP content remains unverified.
- New primary-source review of the MCA CDM Data Framework dated 20-Nov-2026: IEPF-2 Corporate Entity and Compliance Master (row 1; catalogue count 57,874) and IEPF-4 Share Transaction Details (row 3; catalogue count 24,397) are both CAT-3 Restricted Access. IEPF-2 includes corporate identity fields but also registered-office address, Nodal Officer details and DSC/DIN/PAN fields; IEPF-4 contains investor-wise names, addresses, PAN/Aadhaar/passport, folio/DP identifiers, holdings and accrued benefits.
- Updated files: data/forgotten-shareholders/national-issuer-import-runbook.md (new explicit CAT-3 privacy/evidence boundary); tools/test_forgotten_shareholders_evidence.py (one regression test preventing raw CAT-3 ingestion and preserving restricted/unresolved status); this progress log. No issuer, annual-report, exchange-event or IEPF filing records were added or promoted.
- Pre-commit checks: exact source assertions for both CAT-3 dataset names, restricted classification, prohibited raw ingestion, 70+70 check scope and “not filed” distinction passed against the proposed text. Full Python suite must run on the new commit.
- Evidence: MCA CDM framework https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf (rows 1 and 3); MCA company master portal https://www.mcacdm.nic.in/company-master-details. GitHub sync run https://github.com/ashubagri/Varta/actions/runs/49911314305; Pages run https://github.com/ashubagri/Varta/actions/runs/49911873716; site-check run after assertion correction https://github.com/ashubagri/Varta/actions/runs/49911425763.
- IEPF research scope remains 140 checks (70 IEPF-2, 70 IEPF-4); no original issuer-specific filing records were added in this batch. Restricted CAT-3 source records are not accessed. No investor personal information was accessed or published.


## 17 December 2026 — normalized exchange lifecycle event contract

- Re-inspected live main at 4ffc36a149b8f5e2630d074c7958f2dd31dfb72a, the progress log, 20-column company-history-events register, 155-row delisting-evidence register, lifecycle UI and evidence tests.
- Confirmed the current history UI still consumes free-text event_type values from 31 company-history-events rows. The separate delisting register contains 155 notice/evidence rows. A free-text label alone cannot reliably distinguish trading suspension, suspension revocation, restoration, effective delisting, rescission, same-security relisting and admission of a successor security.
- Added data/forgotten-shareholders/exchange-lifecycle-event.schema.json with a normalized event vocabulary, explicit security_continuity and conversion_evidence_status, separate event/announcement dates, symbol and ISIN before/after fields, order/notice reference, source provenance (authority/title/URL/document date/retrieval date/page/hash), and mandatory interpretation limits.
- Schema invariants: relisting_same_security requires same_security plus before/after ISINs; successor_security_admission requires successor_security plus a successor security ID; delisting_rescinded must carry an explicit caveat that rescission alone does not establish trading restoration. Unresolved conversion remains representable and is never inferred.
- No existing free-text event rows were silently migrated or promoted. Current counts remain 31 company-history event rows and 155 delisting-evidence rows; no new issuer/security facts are claimed.
- Official design reference for status/outcome distinctions in GitHub automation is https://docs.github.com/en/actions/reference/workflows-and-actions/contexts (steps.outcome vs steps.conclusion); exchange-event facts continue to require exchange/issuer primary notices.
- Commit adding schema: 840710b18a49c16bdb0f7c779b5979517ed80055. A schema-specific regression test and CI/Pages validation are still pending; do not claim the schema is integrated into the UI until that work is complete.
- Privacy: schema contains corporate/security event fields only; no investor identifiers, shareholder names, folios, PAN/Aadhaar, addresses, DP/client IDs, signatures or certificate images.


### Schema regression and publication check addendum — 17 December 2026

- Added `test_exchange_lifecycle_schema_separates_relisting_and_successor_admission` to `tools/test_forgotten_shareholders_evidence.py`; it parses the schema with Python's standard `json` module and asserts distinct lifecycle types, continuity values, evidence status and mandatory provenance/interpretation fields.
- Re-fetched the schema from GitHub after commit `840710b18a49c16bdb0f7c779b5979517ed80055`; the published repository file is valid JSON (4,296 bytes). Re-fetched the regression test and confirmed the test is present.
- The progress-log and test updates are separate GitHub contents commits (`cdf73c21ccfdd85c13e10ed4a7836c598c00f609` and `08e49e9b769b3bfce6906228990d45f0b2402e6d` respectively). Commit-run lookup returned no workflow runs for the final SHA; do not infer that tests ran. A local full Python suite was not executed in this automation environment.
- Live Pages checks for `company-history-tracker.html` and the new schema JSON returned internal errors in the web reader. Pages deployment/live HTTP publication for the new commits is not verified.
- Next implementation step is to wire the normalized schema into lifecycle rendering and migrate only records with sufficient source data; current 31 free-text events and 155 notice rows remain unchanged and must not be treated as fully normalized.


## 17 December 2026 — exchange lifecycle schema required-field regression repaired

- Inspected live main at 615e02ab9cd1e18e14b865401a8e0199fe838202, the latest progress log, exchange lifecycle JSON Schema, tracker UI, Python evidence tests and recent Actions runs.
- The latest completed site-check run for code commit e739660f00f2bcc66258fba5e6636273000468d8 failed in the combined “Compile Python maintenance tools” step (run 49932692212). Its unittest suite includes test_exchange_lifecycle_schema_separates_relisting_and_successor_admission, which explicitly requires security_continuity and conversion_evidence_status in the schema top-level required array. The published schema declared both as properties but omitted them from required, making the regression test fail.
- Corrected data/forgotten-shareholders/exchange-lifecycle-event.schema.json by adding security_continuity and conversion_evidence_status to the top-level required array. This makes every normalized event explicitly state whether security continuity is same, successor, issuer-only, unresolved or not applicable, and whether conversion evidence is verified, partial, unresolved or not applicable. Existing conditional rules for same-security relisting and successor-security admission remain intact.
- Pre-commit validation in this run: parsed the modified JSON successfully and asserted both fields are present in top-level required. The repository's existing Python regression test contains the same assertions. Full unittest/site checks must run on the resulting commit; no local full suite is claimed.
- No legacy company-history events or 155 delisting-evidence rows were migrated or promoted. The 31 free-text event rows remain legacy display records; no normalized lifecycle event data rows have yet been asserted as verified. Tracker UI integration remains outstanding.
- Latest observed repository workflow state before this repair: Pages deployment for commit 615e02ab9cd1e18e14b865401a8e0199fe838202 succeeded (run 49940280637); the automated status-manifest workflow was still running at inspection; CodeQL push run 49940282242 succeeded. The prior code site-check failed as above. Live Pages URL checks are required after the new Pages run.
- Current MCA/IEPF source check: MCA IEPF FAQ lists IEPF-2 as statement of unclaimed/unpaid amounts and nodal-officer details, IEPF-4 as statement of shares transferred and unclaimed/unpaid amounts not transferred, and IEPF-5 as claimant application; public search and official service entry points are documented by MCA. These public descriptions do not authorise ingestion of investor-wise attachments. Sources: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html and https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html (retrieved 2026-12-17).
- Files changed in this batch: data/forgotten-shareholders/exchange-lifecycle-event.schema.json; data/forgotten-shareholders/progress-log.md. No issuer, security, annual-report, dividend or IEPF filing evidence records were added. No investor personal data was accessed or published.


## 17 December 2026 — normalized lifecycle test import repaired; latest CI failure diagnosed

- Inspected live main, progress log, normalized exchange lifecycle feed/schema, tracker UI, test suite, site-check workflow and Actions run 49952631342 for commit daae183a0381469d3f9542e9e2dcff6e7605b586.
- The site-check job failed in the Python regression suite: 64 tests ran; 63 passed and one errored. Exact error: NameError: name 'json' is not defined in test_normalized_lifecycle_feed_is_separate_and_rendered at the json.loads call. The test imported json only inside a different test method, so the module-level reference was undefined.
- Fixed tools/test_forgotten_shareholders_evidence.py by adding a module-level import json. Commit: 1457a119a18c013094f5faa65e14671214461017. This is a test harness defect; it does not indicate a production lifecycle feed or UI defect.
- The site-check and GitLab mirror runs for the fix were created: 49960430757 and 49960430706. At log preparation they were queued; no test pass or deployment is claimed. Site-check workflow runs Python compilation, importer help, full unittest discovery, HTML/local-link validation and browser tests. Pages URL checks attempted during this run returned internal access errors for both company-history-tracker.html and exchange-lifecycle-events.json.
- Fresh official MCA IEPF FAQ lookup confirms IEPF-5 is a web form and says professional help is not required; MCA states the claimant can file it independently and describes the official workflow. VARTA must preserve this free self-help route and must not imply that paid intermediaries are appointed or required. Source: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website/iepf-5-Claimant.html (retrieved 2026-12-17). MCA IEPF service page also lists the official Search Unclaimed/Unpaid Amount and Shares facility: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html (retrieved 2026-12-17).
- Scope counts unchanged: 350 annual-report issuer-period rows (10 reviewed, 340 outstanding); 140 IEPF issuer/form checks (70 IEPF-2, 70 IEPF-4); 70 starter identity rows requiring reconciliation; normalized lifecycle feed remains 0 events. No legacy events or CSE notice rows were promoted.
- Files changed in this batch: tools/test_forgotten_shareholders_evidence.py. This progress-log entry records diagnosis and source evidence only; no issuer/security facts or IEPF filing statuses were changed.
- Privacy: no investor names, folios, PAN/Aadhaar, addresses, DP/client IDs, bank details or certificate images accessed or published.

## 17 December 2026 — SecUR NSE suspension chronology reconciled from original circulars

- Retrieved original NSE circular CML65035 (12-Nov-2024). It lists SECURCRED and states trading suspension effective 13-Dec-2024 for Regulation 33 non-compliance. Crucially, it also provides that after 15 days of suspension, trading would be allowed on the first trading day of every week on Trade-for-Trade (Z category) basis for six months, subject to the circular's compliance framework. Source: https://nsearchives.nseindia.com/content/circulars/CML65035.pdf
- Rechecked original NSE circular CML67608 (17-Apr-2025): it imposes a separate suspension effective 21-Apr-2025 because the company was not found at its registered office and had not satisfactorily responded to NSE's show-cause notice. Source: https://nsearchives.nseindia.com/content/circulars/CML67608.pdf
- Located NSE circular CML68532 (13-Jun-2025) in a reproduced copy. It expressly clarifies that SecUR had been suspended under CML65035, but its weekly Trade-for-Trade trading was discontinued effective 21-Apr-2025 due to the separate CML67608 suspension. Reproduced copy: https://www.smifs.com/files/downloads/638858410364606169_Discontinuation%20of%20weekly%20trading%20in%20Securities%20of%20Techindia%20Nirman%20Limited%20w.e.f.%20July%2001%2C%202025.pdf. Official NSE archive copy still needs capture.
- The apparent 13-Dec-2024 versus 21-Apr-2025 discrepancy is therefore materially reconciled as sequential regulatory/trading-mode events, not a simple date contradiction. Actual weekly trades, any restoration after 21-Apr-2025, and BSE's full chronology remain unverified.
- Added SEC-0091 (CML65035) and SEC-0092 (CML67608/CML68532) to issuer-security-history.csv. Existing SEC-0088/0090 records remain intact; no speculative restoration event was added.
- No investor personal data was accessed or published. No annual-report or IEPF filing status was changed.

## 17 December 2026 — MCA authenticated OGD preflight timeout remediation

- Inspected scheduled sync run 49939813666 and its redacted job log. The repository Actions secret is configured (the key-presence check passed); DNS and TLS to api.data.gov.in passed; the unauthenticated probe returned HTTP 400 as expected without a key. The authenticated resource request timed out on all three 45-second attempts. No HTTP 401/403 key rejection was observed, and the importer was correctly skipped.
- Verified the current official resource Swagger document at https://www.data.gov.in/backend/dataapi/v1/swagger/4dbe5667-7b6b-41d7-82af-211562424d9a. It identifies the resource endpoint host as api.data.gov.in, the resource path /resource/4dbe5667-7b6b-41d7-82af-211562424d9a, query parameter api-key, and JSON/CSV/XML output. This official API contract is retained; the third-party report of an endpoint migration is not sufficient to override the live official Swagger host.
- Identified a second, definite client-side defect: the importer capped its own authenticated preflight to min(timeout, 12 seconds) and min(retries, 1), even when the workflow requested a 45-second timeout and three retries. This could cause a second avoidable timeout after the workflow preflight succeeded.
- Remediation committed in this batch: use a dedicated 120-second preflight timeout with the configured retry budget; route the workflow preflight through the same tested importer function; avoid repeating the preflight when the workflow has already validated it; write a redacted, actionable preflight detail into the GitHub Actions step output and status manifest; add an offline regression test asserting the configured timeout/retry budget is honoured.
- No API key value was read, printed, copied, or changed. The current secret-presence check does not prove the key itself is valid. The next scheduled/push-triggered run must verify whether the 120-second request succeeds. If it still times out, the blocker is upstream/network/API service availability and must be escalated to the OGD portal support contact; no alternative endpoint will be guessed.
- No issuer rows were imported or identity statuses upgraded by this code change. A successful API fetch will still create candidates only; CIN, historical name continuity, listing/security history, IEPF and legal successor links require separate evidence.
- Official OGD resource Swagger: https://www.data.gov.in/backend/dataapi/v1/swagger/4dbe5667-7b6b-41d7-82af-211562424d9a ; official API help: https://data.gov.in/help .
- Privacy: no investor-level data or personal shareholder details accessed.



## 17 December 2026 — official IEPF-5 free self-filing guidance added

- Freshly checked MCA's official claimant FAQ and IEPF services page on 17-Dec-2026. The claimant FAQ states: professional help is not required; IEPFA has not appointed or empanelled a professional/agency for claims; and no fee applies to filing Form IEPF-5. It describes the MCA V3 online web-form flow and, in the published instructions, subsequent SRN tracking and dispatch-proof steps. Users are directed to confirm current requirements on the live portal because process screens may change.
- Added a dedicated “Free official IEPF-5 self-filing route” section to `iepf-filing-index.html`, with official MCA links, cautious step guidance, the no-fee/no-appointed-agent facts, and explicit privacy limits. It does not collect or reproduce any claimant information and does not submit claims.
- Scope is claimant education only. This adds no issuer-specific IEPF-2/IEPF-4 filing verification and does not reduce the 140-row issuer/form workqueue. Existing restricted CAT-3 dataset boundary remains unchanged.
- Validation before commit: verified insertion marker existed and page was fetched from live default branch with current blob SHA; update committed successfully. The HTML is subsequently re-fetched and Actions site-check/Pages runs must be inspected before deployment is described as successful.
- Source evidence (retrieved 2026-12-17): MCA claimant FAQ https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website/iepf-5-Claimant.html ; MCA IEPF FAQ https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html ; MCA IEPF services https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html .
- Files changed: `iepf-filing-index.html`; `data/forgotten-shareholders/progress-log.md` (this entry). No issuer/security records or filing statuses changed.
- Privacy: no shareholder names, PAN/Aadhaar, folios, DP/client IDs, bank details, addresses, signatures, OTPs or certificate images accessed or published.


## 17 December 2026 — IEPF-5 company-by-company claim distinction added

- Fresh MCA claimant FAQ retrieval confirms that separate IEPF-5 claims are required for separate companies in an amalgamation or demerger; the FAQ gives a demerger example. It also confirms a separate “Shares” claim type. This is a procedural distinction, not a determination of any investor's entitlement.
- Updated `iepf-filing-index.html` to warn users not to assume one SRN covers predecessor and successor issuers and to distinguish a shares-only claim from combined shares-and-amounts.
- Added regression test `test_iepf_guidance_explains_separate_company_claims_for_reorganisation` in `tools/test_forgotten_shareholders_evidence.py`.
- Official source: MCA “FAQs for filing new IEPF-5 — Claimant”, retrieved 2026-12-17: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website/iepf-5-Claimant.html (questions 20 and 24).
- Validation: source text independently rechecked; test assertion matches the added guidance. Full Python/site checks must run on the resulting commit. No filing, issuer status or shareholder record was changed.
- Privacy: no claimant personal data was accessed or published.


## 17 December 2026 — IEPF claim-guidance regression assertion corrected

- Inspected live main and failed site-check run 49977458850 for commit 5d61066e680b36a4a6b77c8da2af59ab3b75ef0b. Python test suite ran 66 tests; 65 passed and one failed in `test_iepf_guidance_explains_separate_company_claims_for_reorganisation` because the assertion expected lowercase “confirm the correct company” while the published page correctly begins the sentence with uppercase “Confirm”. The product guidance itself was present and unchanged.
- Corrected the test to assert the exact complete phrase “Confirm the correct company and current claim type” used by `iepf-filing-index.html`; no weakening of the product requirement and no issuer/claim data changed.
- Pre-commit source assertions executed against the fetched live page and revised test content: all 5 checks passed. Full Python/site/browser suite must run on the resulting commit; not claimed passed until Actions completes.
- The same site-check log prints “OGD preflight passed: resource returned a valid records response”. This is a successful preflight response, not proof of a complete 70-company import or national import. The dedicated sync workflow outcome and imported-row manifest must be checked separately before claiming MCA import progress.
- Files changed: `tools/test_forgotten_shareholders_evidence.py`; `data/forgotten-shareholders/progress-log.md`. No issuer records, normalized lifecycle events, annual-report reviews or IEPF filing statuses were added.
- Privacy: no investor-level personal information accessed or published.


## 17 December 2026 — post-fix CI validation confirmed

- Inspected live default-branch head `e516fa4d952d3f1fd13a57a961b0f84d396930fc`. Site-check run `49983249089` (1779) completed successfully: Python **66/66 tests passed**; site checker parsed 172 HTML files and validated all local href/src targets and sitemap URLs; Playwright passed 87 page/viewport checks across 29 pages and three widths; nine functional recovery journeys and the active OCR reset test passed.
- GitLab mirror run `49983249301` (1903) completed successfully for the same head.
- One non-blocking SEO warning remains: `exchange-event-search.html` is indexable but absent from `sitemap.xml`. Not changed in this batch.
- Lifecycle review: schema has distinct suspension, restoration, delisting, same-security relisting and successor-security admission types with continuity/evidence gates; normalized feed remains **0 events** pending primary issuer/security-level evidence. No legacy or queue row was promoted.
- MCA sync manifest remains run `49939813666`: authenticated preflight failed, import skipped; 70-row file is only starter-cohort candidate scope. No successful import observed.
- Pages deployment remains unconfirmed: live tracker and JSON endpoints could not be retrieved by public-page check. CI/mirror success is not a Pages deployment confirmation.
- Fresh MCA claimant FAQ (retrieved 2026-12-17) confirms separate IEPF-5 claims for separate companies in amalgamation/demerger, a distinct “Shares” claim type, no filing fee, and no appointed/empanelled claims agent: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website/iepf-5-Claimant.html . This is procedural guidance, not issuer-specific IEPF-2/4 evidence.
- Files changed in this log-only commit: `data/forgotten-shareholders/progress-log.md`. No issuer/security rows, lifecycle events, filing statuses or personal data changed.
- Privacy: no shareholder names, folios, PAN/Aadhaar, bank details, addresses, DP/client IDs, signatures, OTPs or certificate images accessed or published.


## 17 December 2026 — normalized exchange lifecycle evidence display expanded

- Inspected the live default-branch lifecycle schema, empty normalized feed, company-history tracker, and regression suite. The strict schema already captures announcement/event dates, before/after symbols and ISINs, continuity classification, conversion-evidence status, order/notice reference, reason, source provenance and interpretation limits; the normalized history table previously displayed only a subset of those fields.
- Updated `company-history-tracker.html` so every future schema-valid normalized event displays announcement and event dates; before/after symbol and ISIN; issuer/security continuity; conversion-evidence status; order/notice reference; reason; evidence classification and source link. The empty-feed row spans all nine columns and still explicitly states that an empty feed is not proof no event occurred.
- Added regression test `test_normalized_lifecycle_ui_exposes_full_event_evidence_fields` in `tools/test_forgotten_shareholders_evidence.py` to require every schema field and the corresponding table headings/empty-state layout.
- Added the already-published `exchange-event-search.html` URL to `sitemap.xml`, resolving the previously recorded indexable-page omission.
- Files changed: `company-history-tracker.html`, `tools/test_forgotten_shareholders_evidence.py`, `sitemap.xml`, and this progress log. No normalized event records were fabricated or migrated; the feed remains 0 verified events pending primary issuer/security-level evidence. No shareholder personal data accessed or published.
- Validation performed before commit: source replacement guards passed; new test assertions match all eight rendered event fields and the nine-column empty state; sitemap contains exactly one exchange-event-search URL. Full Python/site/browser and GitLab mirror validation will be checked on the pushed commit before deployment is claimed.


## 17 December 2026 — first primary-source exchange lifecycle records normalized

- Reviewed the official Calcutta Stock Exchange company database entry for MAA LEAFIN And CAPITAL LTD, CSE scrip 023476. It records CSE Date of Listing 1996-05-06 and Company Status “De-listed” (official database record, retrieved 2026-12-17): https://www.cse-india.com/listi/database/1220.
- Reviewed the official CSE notice dated 2023-03-23, reference CSE/LD/15801/2023. It states that 217 companies are being delisted under SCRR Rule 21(2)(b); MAA LEAFIN And CAPITAL LTD appears at serial 103, scrip 23476, page 3: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=3.
- Added exactly three normalized records for existing VARTA issuer ID VFS-0039 / CSE scrip 023476: (1) listing_admission, event date 1996-05-06; (2) delisting_proposed, announcement date 2023-03-23 with event_date deliberately null; (3) post_delisting_status, observed from CSE's database snapshot retrieved 2026-12-17 with event_date deliberately null.
- The operative individual delisting effective date, exit-offer outcome, CIN/ISIN continuity, successor mapping, shareholder conversion and IEPF transfer remain unresolved. No status reversal, suspension, relisting or holder entitlement was inferred. All three records carry primary CSE source provenance, retrieval date and interpretation limits.
- Updated `exchange-lifecycle-events.json` coverage from 0 to 3 normalized events across 1 issuer; added two official CSE sources to `official-data-access-register.csv`; updated regression tests to check the three records and ensure unknown dates and conversion status stay unresolved.
- Files changed: `data/forgotten-shareholders/exchange-lifecycle-events.json`, `data/forgotten-shareholders/official-data-access-register.csv`, `tools/test_forgotten_shareholders_evidence.py`, and this progress log. No shareholder personal data accessed or published.
- Primary source references retrieved 2026-12-17: CSE database lines 757–763 (scrip 023476, De-listed, listing date 1996-05-06); CSE notice lines 7–12 and 127 (notice date/reference, Rule 21(2)(b), serial 103).


## 17 December 2026 — validation confirmed and second CSE issuer normalized

- Validation for parent code/data commit `a5bc3291db0a68ccc369aacfdeb5e6863c98e398`: GitHub Actions site-check run `49987157531` passed **68 Python tests**, parsed 172 HTML files, validated all local href/src targets and sitemap URLs, and reported **0 SEO warnings**. Browser checks passed **87 page/viewport checks across 29 pages and 3 widths**, nine functional recovery journeys, and the active OCR worker reset/privacy test. GitLab mirror run `49987157518` passed; GitHub Pages build/deployment run `49987155640` passed.
- Retrieved the deployed tracker, normalized JSON feed and sitemap after deployment. The live feed returned 3 normalized events across 1 issuer; the live sitemap returned 161 URLs including `exchange-event-search.html`.
- Added four further issuer-level events for existing VARTA ID VFS-0080, ASHA AGRO INDUSTRIES LTD / CSE scrip 11107: (1) CSE listing date 1993-09-28; (2) a CSE 2014-era trading-status snapshot reading SUSPENDED, with event date left null and evidence status partial_primary because no operative suspension date/order is supplied; (3) CSE/LD/15801/2023 delisting notice dated 2023-03-23, serial 10, with event_date left null; (4) current CSE database status snapshot De-listed, observed 2026-12-17, with event_date left null.
- The CSE 2014-era disclosure page also contains director-level personal fields; VARTA copied none of those fields. Only issuer-level scrip/status/date information was used. CSE's current database status and older suspension snapshot are displayed as distinct dated/undated evidence; no suspension duration, restoration, effective delisting date, ISIN link, successor mapping or shareholder entitlement is inferred.
- Added two official CSE source-register entries for the issuer-level trading-status disclosure and current database record. The 2023 CSE notice source was already registered in the preceding batch. Updated coverage to **7 normalized events across 2 issuers**, with 2 of 217 CSE notice rows represented by normalized issuer records.
- Files changed in this batch: `data/forgotten-shareholders/exchange-lifecycle-events.json`, `data/forgotten-shareholders/official-data-access-register.csv`, `tools/test_forgotten_shareholders_evidence.py`, and this progress log. New regression test verifies suspension snapshot and delisting remain separate and dates/ISINs are not invented. No shareholder or director personal data accessed, copied or published.


## 17 December 2026 — lifecycle evidence-level regression assertion corrected

- GitHub Actions site-check run `49987629114` on commit `8c21702e570582ac862348d0578718502d6a237d` executed 69 tests and found one test-only failure in `test_normalized_lifecycle_feed_is_separate_and_rendered`: a generic assertion required every normalized event to be `verified_primary`, while the Asha Agro historical suspension snapshot is intentionally `partial_primary` because the source gives no operative suspension date/order.
- The evidence data is unchanged. Corrected the generic test to permit both `verified_primary` and `partial_primary`; the issuer-specific Asha test continues to require the suspension row to remain `partial_primary` with a null event date and no ISIN mapping. No evidence status was upgraded.
- The same commit's GitLab mirror passed and GitHub Pages deployment completed successfully, but the site-check remains failed until this test correction is validated.
- Files changed: `tools/test_forgotten_shareholders_evidence.py` and this progress log. No issuer/event records changed. Privacy: no shareholder or director personal data accessed, copied or published.


## 17 December 2026 — third and fourth CSE issuers normalized

- Validation of correction commit `1630b8308c7c929f701ee102bbde105fefd0150b`: GitHub Actions site-check run `49987724626` passed **69 Python tests**, parsed 172 HTML files, validated all local href/src targets and sitemap URLs, and reported **0 SEO warnings**. Browser checks passed **87 page/viewport checks across 29 pages and 3 widths**, nine functional recovery journeys and the OCR reset/privacy test. GitLab mirror run `49987724600` passed; Pages build/deployment run `49987721966` passed.
- Added six primary CSE lifecycle records for two existing VARTA issuer IDs: ABNER PHARMACEUTICALS LTD (VFS-0073, scrip 11160) and ALEXCON EXTRUSIONS LTD (VFS-0075, scrip 11186). For each: original CSE listing date (Abner 1987-05-02; Alexcon 1991-12-27), the CSE 23-Mar-2023 Rule 21(2)(b) notice (serials 3 and 5 respectively; announcement date only, event_date null), and the current CSE database De-listed status snapshot observed 2026-12-17 (event_date null).
- Abner's separate NSDL May-2001 former-name/ISIN evidence remains a separate identity lead; it does not prove that CSE scrip 11160 or any physical certificate maps to the later name/ISIN. No such bridge was added. No ISIN, CIN, BSE/NSE security, successor, exit-offer payment or holder entitlement was inferred for either CSE scrip.
- Added two official CSE database source-register entries and a regression test for both issuers. Coverage now records **13 normalized events across 4 issuers**, representing 4 of 217 CSE notice rows; remaining notice rows are not treated as verified lifecycle events.
- Files changed: `data/forgotten-shareholders/exchange-lifecycle-events.json`, `data/forgotten-shareholders/official-data-access-register.csv`, `tools/test_forgotten_shareholders_evidence.py`, and this progress log. No shareholder or director personal data accessed, copied or published.


## 17 December 2026 — DSE suspension evidence added without cross-exchange security inference

- Validation for commit `7a1514ecc41b1ec1b54d026a30e9da8c6e30c863`: GitHub Actions site-check run `49988076031` passed **70 Python tests**, parsed 172 HTML files, validated all local href/src targets and sitemap URLs, and reported **0 SEO warnings**. Browser checks passed **87 page/viewport checks across 29 pages and 3 widths**, nine functional recovery journeys and the OCR reset/privacy test. GitLab mirror run `49988076042` passed; GitHub Pages build/deployment run `49988073290` passed.
- Added four source-backed events for existing VARTA issuer VFS-0074, AIRCOMMAND AIRTECHNICS LTD: CSE listing date 1993-08-13 (scrip 011086); DSE trading suspension dated 2002-03-04 (file no. 6406; DSE list as at 29-Oct-2012, row 37); CSE delisting notice dated 2023-03-23 (serial 4, scrip 11086; announcement date only); and CSE database De-listed status snapshot observed 2026-12-17.
- Crucially, the DSE file no. 6406 and CSE scrip 011086 are stored as different security IDs. The issuer-name match does not prove security equivalence; the DSE event remains `security_continuity: unresolved` and `conversion_evidence_status: unresolved`. No restoration date, CSE effective delisting date, successor mapping, ISIN or holder entitlement is inferred.
- Extended the lifecycle schema's exchange enum to include DSE, added the official DSE source and CSE database source to the source register, and added regression coverage for the separate exchange/security identifiers.
- Coverage now records **17 normalized events across 5 issuers**, with 5 of 217 CSE notice rows normalized and 1 dated DSE suspension record. Files changed: `exchange-lifecycle-events.json`, `exchange-lifecycle-event.schema.json`, `official-data-access-register.csv`, `tools/test_forgotten_shareholders_evidence.py`, and this progress log.
- Privacy: only issuer/scrip-level evidence was used; no shareholder or director personal data accessed, copied or published.


## 17 December 2026 — MCA OGD duplicate-query and partial-checkpoint failure diagnosed

- Inspected main sync run 49967602959: authenticated preflight succeeded; the importer processed 25 of 70 cohort rows, with 22 query outcomes (including zero-match outcomes) and 3 API connection/timeout failures. The failing rows included connection refused at VFS-0009 and timeouts at VFS-0024 and VFS-0025; the importer stopped after three consecutive failures. It wrote a 25-row partial CSV checkpoint in the runner.
- The partial checkpoint was not committed. The candidate commit step was skipped because the importer returned failure. The later status-manifest step tried git pull --rebase while the candidate CSV was modified but unstaged and failed with 'cannot pull with rebase: You have unstaged changes'. The repository still contains the prior 70-row candidate file; no successful MCA sync or new national import is claimed.
- Inspected separate research run 49967603031: it queried the same 70-company cohort concurrently with a shorter 12-second timeout and one retry, saved 12 rows, recorded 3 API errors and uploaded an artifact but did not commit a repository candidate file. The two workflows had independent concurrency groups and both automatically ran on push, duplicating requests to the same official OGD API. This concurrent load is a plausible contributor to connection failures; upstream API/network instability remains a separate possible cause.
- Repair batch: add configurable exponential retry backoff (5s, 10s, 20s, capped), pace the main importer at 3 seconds between requests, make the research workflow manual-only to avoid duplicate automatic API load, and commit the candidate CSV plus redacted status manifest together in one Git commit. The manifest records whether the current checkpoint is complete, partial or not updated, and counts API-error, exact-name, alias and no-match rows.
- Added offline regression tests for retry backoff, atomic candidate/status checkpointing and manual-only research workflow. Updated ogd-sync-status.json to the latest known failed run with explicit runner-vs-repository row counts and blockers. The current repo candidate file remains 70 rows; the 25-row partial runner checkpoint and 12-row research artifact were not promoted to verified data.
- Files changed: tools/import_ogd_company_master.py, tools/test_import_ogd_company_master.py, .github/workflows/ogd-company-master-sync.yml, .github/workflows/mca-ogd-issuer-research.yml, data/forgotten-shareholders/ogd-sync-status.json, and this progress log. The push will trigger one main OGD sync; the research workflow no longer auto-runs on push.
- Privacy: API key value was not read, printed, copied or changed. The importer exports company-level identity fields only and excludes registered-office addresses, director names and all shareholder personal data.


## 17 December 2026 — workflow test expectations aligned with atomic checkpoint design

- GitHub Actions site-check run 49989075868 on the MCA workflow repair commit failed in the Python suite because two pre-existing tests still asserted the old two-commit workflow layout and one new static test expected the two git-add paths on separate lines. The importer/backoff tests and manual-only research workflow test were not the reported failures.
- Updated the legacy workflow tests to assert the new Detect candidate checkpoint changes step and the single atomic Commit OGD candidate checkpoint and status manifest step. Split the two git-add commands for readability; both files remain staged for the same commit.
- The main OGD workflow run 49989075636 was already running its official authenticated query stage when this test-only repair was prepared. The test-only push does not touch importer/workflow trigger paths, so it does not start another OGD query run. The active run can rebase its candidate/status commit over this test commit.
- Files changed: tools/test_forgotten_shareholders_evidence.py, tools/test_import_ogd_company_master.py (no change expected), .github/workflows/ogd-company-master-sync.yml, and this progress log. The current failing assertions are corrected; validation must pass on the new commit before being claimed.


## 17 December 2026 — CILSON conflicting listing dates and suspension snapshot normalized

- Added five primary-source CSE records for existing VARTA issuer VFS-0014, CILSON FINANCE & INVESTMENT LTD / scrip 13069: CSE database listing date 1995-08-03; CSE profile listing date 05-Aug-1995; profile trading status SUSPENDED with no effective date/order; 2023 CSE/LD/15801/2023 notice (serial 35; announcement date only); and CSE database De-listed status snapshot observed 2026-12-17.
- The two official CSE listing dates are preserved as separate records with evidence_status conflicting; neither is chosen as canonical. The suspension remains partial_primary with event_date null. The 2023 notice remains delisting_proposed with event_date null. The later database status does not supply the effective delisting date or exit-offer outcome.
- Added two official CSE sources to the source register and a regression test proving that listing-date conflict, suspension snapshot and delisting notice remain distinct. No CIN, ISIN, successor, holder conversion or entitlement is inferred.
- Coverage now records 22 normalized events across 6 issuers, 6 of 217 CSE notice rows normalized, and 1 dated DSE suspension record. Files changed: exchange-lifecycle-events.json, official-data-access-register.csv, tools/test_forgotten_shareholders_evidence.py and this progress log.
- Correction to the prior test-alignment note: commit a6f2c7f also split the two git-add commands in the OGD workflow, so it did trigger one additional OGD run. The workflow concurrency setting queues that run behind the active sync rather than cancelling it.
- Privacy: only issuer-level scrip/date/status fields were recorded; no shareholder or director personal data accessed, copied or published.


## 17 December 2026 — conflicting evidence test allowlist corrected

- Site-check run 49989956692 on CILSON commit 3fc39f5 ran 75 tests and found one test-only failure: the generic lifecycle-feed assertion allowed verified_primary and partial_primary but did not yet allow the intentionally used conflicting status for two CSE listing-date sources.
- Updated the generic assertion to allow conflicting while the issuer-specific CILSON regression test continues to require both listing records to remain conflicting and both dates to remain visible. No event data or evidence status was changed.
- Files changed: tools/test_forgotten_shareholders_evidence.py and this progress log. Revalidation is required before claiming the CILSON batch passed.


## 17 December 2026 — MCA importer resume-from-checkpoint repair

- Re-read scheduled run 50000113031 logs. The official endpoint passed authenticated preflight, but query requests repeatedly timed out; the run reached VFS-0008 and stopped after three consecutive failures. It saved an eight-issuer progress checkpoint with three API-error rows, but the checkpoint commit failed while rebasing over another default-branch change.
- The existing importer always initialized an empty output list, so a later scheduled run would start the 70-issuer cohort again instead of continuing from prior candidate records. Its progress detail also used candidate-record row count as if it were issuer count. A successful issuer did not reset the consecutive-error counter.
- Implemented resume behavior: load the existing CSV checkpoint, preserve completed candidate and no-match issuer rows, remove and retry only issuer IDs previously marked API unavailable, skip already completed issuer IDs, and reset consecutive-error count after a successful API response. Added schema validation to prevent silently resuming from an incompatible CSV.
- Added distinct GitHub step outputs for issuers processed during this run and total issuers checkpointed; the status manifest now distinguishes issuer counts from candidate CSV row counts. No candidate match is promoted to verified legal identity.
- Added offline tests for completed-vs-failed checkpoint classification, CSV checkpoint loading and schema rejection. Files changed: tools/import_ogd_company_master.py, tools/test_import_ogd_company_master.py, .github/workflows/ogd-company-master-sync.yml and this progress log.
- This repair does not remove the upstream OGD timeout problem. It makes each future scheduled run continue from durable completed results instead of repeating them. The next live sync must confirm resume behavior and the checkpoint commit before it is treated as operational.


## 17 December 2026 — CSE217-132 Parakaram Technofab cross-exchange evidence review

- Reviewed the official CSE notice CSE/LD/15801/2023: serial 132 lists PARAKARAM TECHNOFAB LTD, scrip 26044, within the 217-company Rule 21(2)(b) delisting notice (notice date 23-Mar-2023).
- Located a separate official Delhi Stock Exchange suspended-company list dated 29-Oct-2012. It records PARAKARAM TECHNOFAB LTD, DSE file no. 8357, suspended 09-Jan-2002. The source labels this identifier as a file number; it is not treated as an ISIN or a proven security crosswalk, and suspension is not treated as delisting.
- Reviewed Sumedha Fiscal Services Limited audited Annual Report FY2023-24. Its standalone and consolidated unquoted-investment schedules list 84,400 shares of Parakaram Technofab Limited at face value Rs.10 and carrying amount Rs.0.01 in Rs. hundreds at both 31-Mar-2023 and 31-Mar-2024. This is an investee-holding disclosure by Sumedha, not an issuer filing or shareholder-level record.
- Secondary company-data aggregators show two materially different same-name CIN candidates (U93000DL1991PLC044637, Delhi; U26920RJ1997PLC014520, Rajasthan). Neither is accepted as the CSE scrip 26044 issuer. Candidate CIN, ISIN, successor, current legal status and entitlement remain blank/unresolved.
- Updated `data/forgotten-shareholders/cse-217-issuer-research-queue.csv` row CSE217-132 with separate source observations, explicit interpretation limits and next verification steps. This raises the queue from 216 to 217 rows with partial research notes; it does NOT make the 217 issuers fully identity-verified or delisted-effective-date verified.
- Sources: CSE notice https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf#page=4 ; DSE suspended list https://www.dseindia.org.in/suspended.pdf#page=25 ; Sumedha Fiscal FY2023-24 annual report https://www.sumedhafiscal.com/ftp/Investors/Annual%20Reports/ar2024.pdf#page=87.
- Privacy boundary maintained: no shareholder names, folios, PAN/Aadhaar, bank details, addresses, DP/client IDs, signatures or certificate images accessed or copied.


## 17 December 2026 — Interactive Financial Services FY2025-26 IEPF disclosure and ISIN conflict review

- Re-opened the issuer's primary Annual Report FY2025-26 (102 pages). Board Report p.17 says IEPF provisions were not applicable for the year and no dividend was recommended. Shareholder information pp.45-46 reports 0 shares in the Central Government/State Government/President of India (IEPF) category as at 31-Mar-2026, and identifies BSE scrip 539692, symbol IFINSER, ISIN INE064T01018 and Satellite Corporate Services Private Limited as RTA.
- Cross-checked the BSE-hosted Draft Letter of Offer dated 26-Sep-2024. It identifies the issuer as Interactive Financial Services Limited, CIN L65910GJ1994PLC023393, incorporation date 24-Oct-1994, historical Ahmedabad/Madras exchange listings, direct BSE listing from 03-Mar-2016, BSE scrip 539692 and ISIN INE064T01018. This provides primary legal-identity and security evidence for the current BSE security.
- Identified a material conflict: SEBI's current alphabetical ISIN directory separately lists the exact issuer name INTERACTIVE FINANCIAL SERVICES LIMITED with ACTIVE ISIN INE395601011. Do not overwrite or merge this with the issuer/BSE evidence for INE064T01018. Both observations are retained pending official ISIN allotment/cancellation and CIN linkage evidence.
- Added the FY2025-26 annual-report IEPF disclosure to `iepf-public-disclosures.csv`; refreshed the FY2025-26 issuer-year row; annotated the ISIN conflict in `issuer-security-history.csv` and `issuer-verification-register.csv`. IEPF-2/IEPF-4 filings remain unverified: an annual-report statement of non-applicability and a zero IEPF category at one year-end do not prove no historical filing or transfer.
- Primary sources: issuer annual report https://www.ifinservices.in/wp-content/uploads/2026/09/annual-report-25-26.pdf#page=17 ; BSE-hosted Letter of Offer https://www.bseindia.com/corporates/download/11063/Rights/DLOF_IFSL_Final_20240926194646.pdf#page=33 ; SEBI ISIN directory https://www.sebi.gov.in/isin/isin_i.html.
- Privacy boundary maintained: no shareholder names, folios, PAN/Aadhaar, bank details, addresses, DP/client IDs, signatures or certificate images copied.


## 17 December 2026 — CSE217-132 evidence wording regression repaired

- Site-check run 50031062757 executed 78 tests and failed one existing assertion because the newly expanded CSE217-132 lineage text did not contain the literal word `unresolved`; the evidence itself remained explicitly limited, but the test contract was not met.
- Corrected the row wording to state explicitly that issuer identity and security continuity remain unresolved. No CIN, ISIN, successor or holder entitlement was added. The next site-check run on the corrected commit is the release gate.


## 17 December 2026 — CSE217-132 evidence test wording completed

- The next site-check run (50031414273) confirmed the first wording assertion was fixed but exposed a second exact-phrase assertion requiring `does not establish` in the conflict/gap or next-step field. Added an explicit sentence that the CSE scrip, DSE file and Sumedha investee holding are not established as one legal issuer/security. No identifiers or continuity links were inferred. Re-run validation on the next commit.


## 17 December 2026 — final literal evidence-test phrase correction

- Site-check run 50031552140 showed the evidence row used “do not establish” while a regression assertion requires the exact phrase “does not establish”. Added a grammatically explicit sentence (“This evidence does not establish...”) without changing the unresolved status or adding any identity/security link. Validation is pending on the new commit.


## 17 December 2026 — Ankush Finstock historical exchange evidence review

- Located a BSE-hosted Stakeholders Empowerment Services research report dated 21-Aug-2014 for Ankush Finstock Limited. It identifies BSE code 531519, face value ₹10, and states that the company's shares were listed on BSE and Ahmedabad Stock Exchange. The report is third-party research hosted by BSE, not an original exchange admission order or issuer annual report.
- Cross-checked BSE cash-market disclosure datasets for February and April 2014, which separately include scrip 531519 under the Ankush Finstock name. This corroborates historical market-data presence, not present-day listing or security continuity.
- Added provisional evidence row HLE-0003 to `historical-listing-evidence.csv`. No ISIN, original admission date, Ahmedabad scrip, suspension/delisting event, current status or successor security was inferred. The 5 FY coverage rows remain unreviewed; no annual report or IEPF filing was found/verified in this research pass.
- Sources: BSE-hosted SES report https://www.bseindia.com/download/Research_Report/Report/531519/2013-14/Ankush%20Finstock%20Ltd_SES_BSE%20Mandate%20II%20Quarter%20Update%201.pdf ; BSE Feb-2014 cash-market dataset https://www.bseindia.com/downloads1/Underlying_Disclosurer_under_LEIPS_Cash_Feb.pdf#page=160 ; BSE Apr-2014 cash-market dataset https://www.bseindia.com/downloads1/Underlying_Disclosurer_under_LEIPS_Cash_Apr.pdf#page=139.
- Privacy boundary maintained: no shareholder-level personal data accessed or copied.


## 17 December 2026 — Global Blooms (India) issuer identifier reconciliation

- SEBI's official alphabetical ISIN directory lists the exact issuer name GLOBAL BLOOMS (INDIA) LIMITED with fully paid equity ISIN INE402601012 and status ACTIVE.
- MCA's official Coimbatore defaulting-company list independently records the exact issuer name at registration number 5659 (row 2675, p.49). This is a government-hosted name/registration cross-reference, not a complete CIN master extract.
- Secondary company-data sources map the exact name and registration number to candidate CIN U00000TZ1994PLC005659 and describe the company as unlisted. Those are secondary claims only; they are not promoted to verified CIN or exchange status. An ACTIVE ISIN entry is not proof of current exchange trading/admission.
- Updated VFS-0024 in issuer-verification-register.csv with the separate official observations and explicit gaps. No annual report, issuer-specific IEPF filing, original exchange admission record, RTA or successor-security chain was verified in this pass; the five FY coverage rows remain unchecked.
- Sources: SEBI ISIN directory https://www.sebi.gov.in/isin/isin_g.html ; MCA Coimbatore defaulting-company list https://www.mca.gov.in/Ministry/Defaultingcomp/COIMBATORE.pdf#page=49 ; secondary CIN candidate https://www.zaubacorp.com/GLOBAL-BLOOMS-INDIA-LIMITED-U00000TZ1994PLC005659.
- Privacy boundary maintained: no shareholder-level personal data accessed or copied.


## 17 December 2026 — Main-branch IEPF disclosure smoke-test correction

- Main-branch site-check run 50035070278 failed only at the IEPF filing-index browser smoke test: the test still expected 3 public-disclosure rows, while the live table now correctly renders 4 rows after the FY2025-26 Interactive Financial Services disclosure was added. The HTML/link validation step passed; the browser assertion timed out on the stale expected count.
- Updated `tools/check_mobile_pages.py` on main to expect 4 disclosure rows. Commit: 82bc55ed6d9a3e50f674d11b2ed91838b3132076. Re-run validation is pending; do not call the workflow green until the new run succeeds.
- Current coverage audit: 350 issuer-year rows exist; 10 have an annual-report review status and 340 do not have a completed review (335 not yet checked and 5 restricted/login or paid access). The 10 reviewed rows are not 350 reviews. The 140 IEPF-2/IEPF-4 index rows all remain unverified for original issuer-specific filings; public annual-report aggregate disclosures are tracked separately. The issuer verification register contains 123 records, but many are partial leads rather than fully reconciled identities.
- No unverified CIN, ISIN, exchange status, successor or shareholder entitlement was inferred. No shareholder personal data was accessed or copied.


## 17 December 2026 — Interactive Financial Services depository cross-check

- Added SEC-0093 to `issuer-security-history.csv` after locating NSDL's May-2020 issuer details PDF. The official NSDL directory lists INTERACTIVE FINANCIAL SERVICES LIMITED, ISIN INE064T01018, as Listed and Active as of 31-May-2020. CDSL's parent-company information independently associates Interactive Financial Services Ltd with INE064T01018.
- This materially strengthens the existing issuer/BSE link for CIN L65910GJ1994PLC023393 and BSE scrip 539692, which are also printed in issuer-originated BSE disclosures. It does NOT resolve SEBI's separate current directory entry for the exact issuer name with ISIN INE395601011. Both ISIN observations remain recorded; no merge or deletion is made without SEBI/depository allotment and cancellation history.
- No holder-level continuity or entitlement is inferred. Next step is official ISIN allotment/corporate-action/cancellation linkage for INE395601011.
- Sources: NSDL Issuer Details May 2020, p.13 https://nsdl.co.in/downloadables/Issuer%20Details%20May%202020.pdf#page=13 ; CDSL parent-company information https://www.cdslindia.com/publications/FII/Parent%20company%20information/Apex.html ; SEBI ISIN directory https://www.sebi.gov.in/isin/isin_i.html.


## 17 December 2026 — IFSL 2025 rights issue terms and aggregate allotment recorded

- Reviewed the issuer's official Letter of Offer dated 13-Jan-2025 and FY2024-25 Annual Report. The offer specifies 13 rights equity shares for every 10 fully paid equity shares held on record date 17-Jan-2025, issue price ₹30 per share (₹10 face value + ₹20 premium), opening 27-Jan-2025 and closing 05-Feb-2025. The FY2024-25 Board Report states 39,17,030 rights shares were allotted on 10-Feb-2025 and paid-up capital rose from 30,13,100 to 69,30,130 shares.
- Added CA-0005 to `corporate-action-history.csv`, linked to CIN L65910GJ1994PLC023393, BSE scrip 539692 / ISIN INE064T01018. The row expressly limits the evidence to issuer terms and aggregate allotment; it does not infer any holder's entitlement, subscription, allotment or credit. It also does not merge the separate unresolved SEBI directory entry INE395601011.
- Sources: issuer Letter of Offer https://www.ifinservices.in/pdf/LOF-IFSL.pdf ; issuer Annual Report FY2024-25 https://ifinservices.in/pdf/Annual%20Reports/IFSL-AR-2024-25.pdf ; BSE-hosted issuer Regulation 30 filing https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/13012025/5dfab760-f389-422b-99a0-23dea21c35a3.pdf#page=3.

## 17 December 2026 — second stale IEPF browser assertion corrected

- The site-check run 50036590245 passed HTML/link checks but failed a second browser assertion in `tools/check_mobile_pages.py`: the IEPF page summary still expected “3 public disclosures; 140 form-status rows” after the fourth public disclosure was added. Updated the expected count to four in commit ae48970e6ce1771a22e4b889f70d80e9e6b08e74. Revalidation is pending; no green CI claim is made until the subsequent run passes.


## 17 December 2026 — Global Blooms CSE scrip crosswalk lead identified

- Reviewed the official Calcutta Stock Exchange Company Database. It records GLOBAL BLOOMS I LTD, CSE scrip 017095, listing date 1997-02-26, status Suspended, paid-up capital ₹34,416,000, address 57-C Race Course, Coimbatore 641018; the State field is shown as KERALA despite the Coimbatore address and is retained as a source-data anomaly.
- Compared this with the existing VFS-0024 Global Blooms (India) Limited leads: SEBI's official directory lists ISIN INE402601012 as ACTIVE; MCA's Coimbatore defaulting-company list records the exact name and registration no. 5659; secondary MCA-derived company data reports paid-up capital ₹34,416,000 and CIN candidate U00000TZ1994PLC005659, with FCI Colony, Coimbatore address. The exact paid-up-capital match is a strong crosswalk lead, but the shortened CSE name and address mismatch mean the legal entity/security link is NOT verified.
- Added provisional HLE-0061 to `historical-listing-evidence.csv` and SEC-0094 to `issuer-security-history.csv`; annotated VFS-0024 in `issuer-verification-register.csv`. All entries explicitly retain the CSE status as Suspended (not delisted) and block ISIN/CSE-scrip merging until MCA name/CIN history and CSE/depository records prove continuity.
- Primary CSE source: https://www.cse-india.com/listi/database/750 (database lines 142–153). Other existing leads: SEBI ISIN directory https://www.sebi.gov.in/isin/isin_g.html ; MCA Coimbatore defaulting-company list https://www.mca.gov.in/Ministry/Defaultingcomp/COIMBATORE.pdf#page=49 ; secondary CIN/capital candidate https://www.zaubacorp.com/GLOBAL-BLOOMS-INDIA-LIMITED-U00000TZ1994PLC005659.
- No annual-report year was marked reviewed; Global Blooms' five FY rows remain unchecked. No IEPF-2/IEPF-4 original filing was verified. No shareholder-level data or entitlement was inferred.


## 17 December 2026 — Global Blooms identity evidence register updated

- Added a separate issuer-identity evidence row for VFS-0024 documenting the primary CSE database observation for GLOBAL BLOOMS I LTD, scrip 017095, and the related official MCA registration-number and SEBI ISIN observations. The row explicitly records the secondary nature of the CIN/capital profile and the address/State anomaly; it does not assert that the CSE and MCA names are one legal entity.
- Commit: 3e541925fb37cd93e17a8b1ca633ffe6d752478f. The CSE historical listing row HLE-0061, security candidate SEC-0094 and issuer-register annotation are in earlier commits a162ce9, d6bfb0b and 3a6170d. GitLab mirror succeeded for 3a6170d; latest mirror and site checks for the current main head are queued.


## 17 December 2026 — Global Blooms CSE proposed-delisting chronology reconciled

- Additional primary-source review found that CSE's own Z-category list titled “List of Z Category Companies to be delisted from CSE” includes GLOBAL BLOOMS (I) LTD at serial 235, code 17095. The CSE company database separately labels scrip 017095 Suspended, and the CSE notice dated 20-Dec-2023 identifies GLOBAL BLOOMS I LTD among non-compliant suspended listed entities. The notice explains that the companies had not submitted compliance data including shareholding patterns and annual reports, and required compliance within 10 days.
- This materially improves the exchange-history record: the issuer has a verified CSE listing and documented suspension/proposed-delisting process. It does NOT establish that a final delisting order was implemented or its effective date. Therefore VARTA continues to show Suspended / proposed delisting; it does not label the issuer finally delisted.
- Updated HLE-0061 and issuer register VFS-0024; added SEC-0095 with all three CSE primary sources and explicit limits. Commits: 894320723494269d769dc39747c37c9fe18c83ee; 274ff81a4b4ce5433e70adaffb920d15a2030b2b; 4a74b4ca128da4f2a47aaa9553662acf8fb27292.
- The separate MCA entity GLOBAL BLOOMS (INDIA) LIMITED remains only a candidate crosswalk: MCA's official defaulting-company list provides exact name and registration no. 5659; secondary MCA-derived profiles provide candidate CIN U00000TZ1994PLC005659 and matching paid-up capital, but no primary MCA name/CIN history was obtained. CSE scrip 017095 is not merged with SEBI ISIN INE402601012.
- Sources: CSE Z-category proposal list https://www.cse-india.com/upload/download/List%20of%20Z%20Category%20Companies%20to%20be%20delisted%20from%20CSE.html ; CSE notice 20-Dec-2023 https://www.cse-india.com/upload/upload/Notice%20to%20the%20Promoter%28s%29_Director%28s%29%20of%20the%20Non-compliant%20Listed%20Company%20Dt%2020122023.pdf#page=2 ; CSE company database https://www.cse-india.com/listi/database/750 ; MCA Coimbatore list https://www.mca.gov.in/Ministry/Defaultingcomp/COIMBATORE.pdf#page=49.
- Coverage remains unchanged: 350 issuer-year rows, only 10 annual-report reviews completed; 140 IEPF-2/IEPF-4 original-filing rows remain unverified. No fabricated review or filing status added; no shareholder personal data or holder entitlement inferred.


## 17 December 2026 — Crystal Credit liquidation chronology expanded; IEPF page test corrected

- Reviewed the Delhi Official Liquidator's public-notice index and found multiple issuer-specific proceedings for CRYSTAL CREDIT CORPORATION LIMITED in CP 389/2001: sale notice 12-Nov-2019; sale notice 17-Dec-2020; e-auction sale notice 16-Nov-2021; order, sale notice, template and terms dated 09-Dec-2022; and a general notice dated 12-Aug-2024 explicitly titled for CRYSTAL CREDITS CORPORATION LIMITED (IN LIQN) in CP 389/2001.
- Delhi High Court cause-list records independently identify CP 389/2001 as RBI v Crystal Credit Corporation Ltd and show later applications in the same proceeding. NSDL's June-2003 publication had already reported the 20-Nov-2002 winding-up order, provisional Official Liquidator appointment and 164 demat requests covering 289,350 shares pending as at 22-May-2003. That demat figure remains historical aggregate data, not a current holder register.
- Updated VFS-0108 and added SEC-0096 in issuer-security-history.csv to preserve the Official Liquidator chronology and limitations. Existing EVT-0029 remains the winding-up event; it is not counted as final dissolution or shareholder distribution. Commits: cabca2fbacb1f4c49c45872b60b0170d56016e60; 5bafcab3eab2fa6f8741d23d9dca4579bd73e43d.
- Separately, the latest site-check run 50041979198 failed because the combined IEPF table now correctly renders 4 public disclosures + 140 form-status rows = 144 rows, while the browser test still asserted 143. The source CSVs were counted: 4 valid public disclosure records and 140 valid form-index records. Updated tools/check_mobile_pages.py assertion to 144 in commit 45f67d922c6264f2458a85802e09ff132eb6375c. A new run must pass before claiming site checks are green.
- The IEPF status data itself was not changed: the 140 original IEPF-2/IEPF-4 filing rows remain unverified; public issuer disclosures remain separate from original form verification. No personal shareholder data or individual entitlement inferred.
- Sources: Official Liquidator public-notice index https://delhiol.com/Web/aspx/Public-Notices.aspx ; Official Liquidator sale/auction index https://delhiol.com/Web/aspx/Sales-Auction-Notices.aspx ; Delhi High Court cause list https://delhihighcourt.nic.in/files/causelistfiles_archive/CauseListFile_0IEU4F2W452.PDF#page=87 and https://delhihighcourt.nic.in/files/causelistfiles_archive/CauseListFile_HH27XAUM.PDF#page=160 ; NSDL June-2003 publication https://nsdl.com/nsdl/2024-07/june-2003.pdf#page=1.


## 17 December 2026 — Aditya Alkaloids primary regulatory identity cross-check

- Reviewed SEBI's official director-debarment list (dated 14-Aug-2001): it names ADITYA ALKALOIDS LTD in regulatory orders dated 17-Dec-1999 and 04-Oct-2000. The official Lok Sabha answer to Unstarred Question 914, answered 25-Jul-2003, lists ADITYA ALKALOIDS among 161 companies against which prosecutions had been launched for vanishing-company offences.
- A separate current secondary MCA-derived company profile reports ADITHYA ALKALOIDS PVT.LTD., CIN U24299TG1991PTC013010, private/unlisted, with an AP-to-Telangana CIN history. The similar name is not a primary legal name-change record. A secondary BSE-action index reports delisting from 17-Feb-1997; another secondary market page shows BSE code candidate 524320 while stating the issuer is not listed. These conflicting secondary details are not accepted as verified security identity.
- Updated VFS-0002 and added an issuer-identity evidence row. The historical ADITYA ALKALOIDS LTD issuer is not merged with the current ADITHYA ALKALOIDS PVT.LTD. candidate. No CIN, ISIN, BSE scrip, annual report, successor or holder entitlement has been assigned. Commits: 8b576ad6ef0b4dd4eb398ffa33bf0a1ae01f0e07; df0f804d201538275815f59ae99014b20fcbc216.
- Primary sources: SEBI official director-debarment list https://www.sebi.gov.in/pmd/debardirector.html ; Lok Sabha answer dated 25-Jul-2003 https://eparlib.sansad.in/bitstream/123456789/451694/1/64619.pdf#page=1. Secondary leads are clearly separated in the register.
- Annual-report and IEPF counts are unchanged by this identity research. The 350 annual-report coverage rows are not newly reviewed by this work; 140 original IEPF-2/IEPF-4 rows remain unverified. No restricted shareholder-level data accessed or copied.

## 17 December 2026 — IEPF browser-test expected row count reconciled

- The IEPF source files contain 4 public disclosure rows and 140 issuer/form rows. The company-history page renders both sources into one combined table, so the correct row count is 144. The previous smoke test asserted 143 and failed at tools/check_mobile_pages.py line 105. Updated the assertion to 144 in commit 45f67d922c6264f2458a85802e09ff132eb6375c. The immediate workflow was cancelled by a later push before completion; the latest main-head test run must be checked separately.
- This is a test-count correction only. It does not verify any additional IEPF-2/IEPF-4 filing or change the evidence status of the 140 form rows.


## 17 December 2026 — second IEPF browser assertion aligned with issuer disclosures

- Inspection of the browser test after the 144-row correction identified one more stale expected count: VFS-0032 has three public issuer disclosures (FY2021-22, FY2024-25 and FY2025-26) plus two issuer/form status rows, so the combined search result is five rows, not four. Updated the filtered assertion in tools/check_mobile_pages.py to expect five in commit 7d008a04727ef2e623a49110d274dd2168e933ca. The filing-only filter remains expected to return two form rows.
- This is a browser-test correction based on the two source CSVs, not a new IEPF filing verification. All original IEPF-2/IEPF-4 form rows remain unverified.


## 17 December 2026 — SEBI lifecycle controls merged; main validation green

- Merged PR #44, “Add SEBI delisting lifecycle controls to VARTA tracker”, into `main`. Merge commit: `99473f78de57cab2355f452b2a40548df6d7418e`. The change adds the official SEBI Delisting Regulations 2021 (as amended 03-Sep-2025) control register, links it from the company-history tracker, and adds regression tests. Controls explicitly distinguish proposed vs effective delisting, exit offer vs holder payment, and same-security relisting vs successor admission; historical proceedings require the regulation version applicable at the event date.
- Main-head GitHub Actions results for the merge commit: VARTA site checks **success** (run 50056221413); GitHub Pages build/deployment **success** (run 50056219011); GitLab mirror **success** (run 50056221445). These runs validate repository workflows; they do not establish nationwide research completeness.
- Current research coverage remains partial: 350 issuer-year annual-report rows, with 10 reviews completed, 5 restricted/inaccessible and 335 unchecked; 140 IEPF-2/IEPF-4 issuer/form index rows remain unverified against original issuer-specific filings; 4 public issuer disclosure records are tracked separately; normalized exchange lifecycle feed contains 22 evidence records across 6 issuers. MCA checkpoint remains 60 candidate records (1 exact match, 30 alias candidates, 27 no-match and 2 API errors), based on source data only through 2023-11-03. Counts are work-queue/coverage counts, not verified entitlements.
- Live GitHub Pages URLs could not be independently fetched in this session, so deployment workflow success is recorded but live-page rendering is not claimed as separately browser-verified. No national completeness claim, no inferred successor mapping, and no shareholder-level data or entitlement added.
- Next highest-priority work: resolve the MCA source freshness/authenticated-data blocker and replace candidate-only issuer identities with primary MCA CIN/name-history evidence; then continue issuer-year and original IEPF filing verification in auditable batches.


## 17 December 2026 — AMI GANGA INFRASTRUCTURE identity crosswalk strengthened (VFS-0005)

- Reviewed SEBI's 14-Sep-1999 public notice: it records the exact historic notice name **AMI GANGA INFRASTRUCTURE LTD.** and the distinctive “Amiganga House” address in Khokra, Ahmedabad.
- Reviewed the 2003 Lok Sabha Standing Committee on Finance report: it independently lists **AMI GANGA INFRASTRUCTURE LTD.** under Gujarat and records incorporation date **18-Feb-1995**.
- Reviewed NFRA's official 2019 CDM reconciliation extract, which explains that its listed-company master data was sourced from MCA's Corporate Data Management system and reconciled against national exchanges. The extract lists **AMIGANGA INFRASTRUCTURE LIMITED**, CIN **L45201GJ1995PLC026762**, status **ACTV**, CDM listing status **Listed**, and the **Ahmedabad Stock Exchange** plus **Vadodara Stock Exchange Limited**. It explicitly classifies the exchange listing as on defunct exchanges.
- The distinctive issuer name, Ahmedabad/Gujarat location and 1995 incorporation chronology strongly corroborate the notice-name crosswalk. The spelling/spacing difference (AMI GANGA vs AMIGANGA) remains a formal name-history check; the register therefore preserves this as a high-confidence historical identity assessment while requiring certified MCA name/CIN history before declaring the legal alias chain closed.
- Updated issuer-verification-register.csv and issuer-identity-evidence.csv. No BSE/NSE scrip, ISIN, successor security, RTA, annual report or IEPF filing was inferred. No holder-level data were accessed or published.
- Sources: SEBI notice https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html ; Lok Sabha report https://eparlib.sansad.in/bitstream/123456789/64610/1/13_Finance_41.pdf#page=16 ; NFRA 2019 CDM reconciliation https://cdnbbsr.s3waas.gov.in/s3e2ad76f2326fbc6b56a45a56c59fafdb/uploads/2023/02/2023021095.pdf#page=8 .

## 17 December 2026 — Gujarat Winding Systems annual report reviewed (VFS-0027)

- Reviewed the issuer annual report for FY2024-25, submitted to BSE on 22-Aug-2025: https://bsmedia.business-standard.com/_media/bs/data/announcements/bse/22082025/5a39dd62-7fe6-455d-8e96-277ee99af3b5.pdf
- The report identifies Gujarat Winding Systems Limited as formerly Hi-Tech Winding Systems Limited, CIN L22122GJ1988PLC010503, BSE scrip 541627, and records a special-resolution name change dated 26-Dec-2024. The report names Skyline Financial Services Private Limited as its RTA for the period.
- Directors' report states no dividend was recommended and Section 125(2) did not apply because no dividend was declared and paid in the preceding year. Searchable report text contains no IEPF or suspense-account text; this is not evidence that no historic IEPF filing or unclaimed shares exist. Secretarial audit says no delisting/proposed delisting occurred during FY2024-25; this is a period-specific statement, not current status.
- Updated issuer-year coverage, public IEPF disclosure, dividend disclosure and RTA evidence registers. No original MCA IEPF-2/IEPF-4 filing history was verified.
- Annual-report coverage now totals 350 rows: 14 reviewed, 5 access-restricted and 331 not yet checked (336 not reviewed). Original IEPF workqueue remains 140 rows, all unverified.

 
## 17 December 2026 — Hitesh Textile Mills historical BSE status corroborated from SEBI primary order (VFS-0028)

- Reviewed SEBI Adjudication Order No. AKD/AO-1-40/2018-19 dated 28-Nov-2018: https://www.sebi.gov.in/sebi_data/attachdocs/nov-2018/1543398761768.pdf#page=12
- The order's paragraph 12.1 table row 20 records Hitesh Textile Mills Ltd. as “BSE: Compulsory Delisted”. Paragraph 14 says BSE, by email dated 27-Sep-2018, confirmed that all 40 noticee companies were “delisted”. Paragraph 13 separately states that Ahmedabad Stock Exchange had been granted exit by SEBI on 02-Apr-2018.
- The SEBI order identifies the issuer at 26 Rajnikant Mansion, 2nd Floor, 51/55 Old Hanuman Lane, Mumbai. This matches the address in the MCA-hosted 1994 registration list already captured for HITESH TEXTILE MILLS LIMITED, CIN L17100MH1994PLC076502. This strengthens the historical notice-name to MCA legal-entity crosswalk.
- Updated issuer-verification-register.csv and appended a dated primary-source observation to historical-listing-evidence.csv. The 2018 status is explicitly historical. No current status, BSE scrip 531284, ISIN, successor security or holder entitlement is inferred.
- Annual-report coverage is unchanged: 14/350 reviewed, 5 restricted and 331 not yet checked. All 140 original MCA IEPF-2/IEPF-4 issuer/form rows remain unverified. This update reviewed no annual report and captured no original IEPF form.
- Next evidence gate: original BSE admission and compulsory-delisting notice/order, scrip 531284 validation, and official NSDL/CDSL ISIN lifecycle records.

 
## 17 December 2026 — live annual-report arithmetic correction and IEPF-2 public search route

- Recounted the live 350-row annual-report CSV directly: 14 reviewed, 5 restricted and 331 not yet checked. The 14 reviewed rows are five Charms Industries, three Front Line Financial Services, one Gujarat Winding Systems (formerly Hi-Tech Winding Systems), and five Interactive Financial Services. Corrected the conflicting 13/332 arithmetic in the research completion audit to 14/331.
- Inspected the official MCA nodal-officer search interface that MCA and the Supreme Court judgment identify as based on the latest company-filed IEPF-2. The page displays company/CIN and nodal/deputy nodal details, includes a legal-use disclaimer and presents CAPTCHA. No issuer query was submitted in this inspection; no IEPF-2 filing result is marked verified.
- The 70 IEPF-2 rows remain open for individually documented, identity-gated public searches. Respect CAPTCHA, the portal's acceptable-use limits and no-bulk-access boundary. The 70 IEPF-4 rows remain limited to public issuer aggregates or authorised access; do not ingest investor-wise data.
- Sources: Supreme Court judgment 2026 INSC 1282, paragraph 14, https://api.sci.gov.in/supremecourt/2022/6954/6954_2022_2_1501_76485_Judgement_27-Nov-2026.pdf#page=12 ; official MCA search https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html .

## 18 December 2026 — Frontline Financial Services FY2020-21 annual report reviewed (VFS-0021)

- Retrieved and reviewed the issuer-hosted 65-page annual report: https://dev.frontlinefsl.com/wp-content/uploads/2022/01/Annual-Report_2020-21.pdf (retrieved 18-Dec-2026). The report cover identifies FY2020-21; corporate information is PDF page 2; directors' report is pp.10-11; secretarial audit is pp.25-27.
- Corporate information p.2 identifies Frontline Financial Services Limited, CIN L65910GJ1991PLC016289, and Link in Time India Private Limited as registrar and share transfer agent for the report period. Directors' report pp.10-11 states that no dividend was recommended for FY2020-21 and that Section 125(2) did not apply because no dividend was declared and paid in the preceding year. This is a period-specific company statement; it does not establish absence of earlier/later unpaid dividends or IEPF filings.
- Secretarial audit pp.25-27 records that trading was suspended at BSE during the audit period and that the SEBI Delisting of Equity Shares Regulations, 2009 were not applicable during that audit period. This does not establish a current trading status or any delisting event. The annual-report PDF text search found no IEPF reference; absence of a text match is not proof of non-filing or absence of unclaimed shares.
- Updated only the FY2021-22 issuer-year coverage row to reviewed; no IEPF-2 or IEPF-4 original filing was marked verified. The report includes blank shareholder attendance/proxy templates; no investor names, folios, DP/client IDs, PAN, addresses, signatures or other holder-level data were copied into VARTA.
- Record status: annual report verified/reviewed; dividend statement verified as a report-period statement; BSE suspension verified as historical period-only observation; current exchange status unresolved; IEPF-2/IEPF-4 original filings unresolved; suspense-account disclosure not located in reviewed sections.
- Coverage arithmetic from live CSV after this row: 351 issuer-year rows; 16 reviewed, 5 restricted/inaccessible, 330 not yet checked. Counts are derived from the status column; prior notes sometimes use the 350-row baseline, so the extra row is retained rather than silently dropped. IEPF original-form workqueue remains 140 rows and no new original filing was verified.
- Sources: issuer Investor's Corner (annual report catalogue, accessed 18-Dec-2026) https://frontlinefsl.com/investors-corner/ ; annual report PDF https://dev.frontlinefsl.com/wp-content/uploads/2022/01/Annual-Report_2020-21.pdf . No separate exchange filing date was established; the report signature date is 23-Aug-2021 and is not represented as an exchange filing date.
- Files changed: data/forgotten-shareholders/issuer-year-coverage.csv and data/forgotten-shareholders/progress-log.md. Tests: CSV header/column count, unique issuer-year key, target-row uniqueness and status arithmetic checked. Latest main parent: 6658845e2779e304da97c6627dd295fa493b490b. In-flight files: none after commit. Next: review the next identity-resolved annual-report PDF and continue primary exchange lifecycle records without conflating suspension and delisting.


## 18 December 2026 — issuer-year label correction for Frontline FY2020-21 review

- Reconciled the annual-report document's explicit cover period against the queue key. The first commit placed the FY2020-21 document in the FY2021-22 row; that was a period-label error. Corrected it before treating the batch as final: restored FY2021-22 to Not yet checked and added a separate reviewed FY2020-21 row. No FY2021-22 review is claimed.
- Evidence remains the issuer-hosted FY2020-21 annual report, 65 report pages, retrieved 18-Dec-2026: https://dev.frontlinefsl.com/wp-content/uploads/2022/01/Annual-Report_2020-21.pdf ; corporate information p.2, directors' report pp.10-11, secretarial audit pp.25-27. No IEPF-2/4 original filing verified; historical BSE suspension only; no delisting inferred.
- Corrected coverage arithmetic: 352 issuer-year rows (one additional FY2020-21 row added); 16 reviewed, 5 restricted/inaccessible, 331 not yet checked. Duplicate issuer-year keys are prohibited; CSV header and all 12-column row lengths validated.
- Files changed in this correction: data/forgotten-shareholders/issuer-year-coverage.csv and data/forgotten-shareholders/progress-log.md. Parent main SHA at correction: f202284a0d2c1dd49d707f30a4565d9613342a56. The prior commit f202284a0d2c1dd49d707f30a4565d9613342a56 is superseded for this data row by this explicit correction. Next work remains a separate FY2021-22 report retrieval/review, not inferred from FY2020-21.


## 18 December 2026 — CSE 217 cohort primary exchange cross-check (four notice entries)

- Cross-checked CSE notice CSE/LD/15801/2023 dated 23-Mar-2023, page 1, serials 1–4, against CSE's live company database and detail endpoint.
- Added a separate evidence batch at `data/forgotten-shareholders/cse-217-primary-crosscheck-2026-12-18.md`; four notice entries retained, with two current CSE database De-listed observations (ABNER PHARMACEUTICALS LTD, scrip 011160; AIRCOMMAND AIRTECHNICS LTD, scrip 011086), one explicit conflict (A C E LABORATORIES LTD: index says De-listed while detail page says trading SUSPENDED), and one current database re-check incomplete (A R M POLYMERS LTD).
- The CSE notice states that the 217 companies are being delisted under Rule 21(2)(b). This batch does not infer dissolution, investor entitlement, successor security, CIN, ISIN, RTA or claim route. No investor-level data was copied.
- Sources and retrieval date (18-Dec-2026): CSE notice https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf (p.1); CSE database https://www.cse-india.com/listi/database ; CSE detail endpoint https://www.cse-india.com/listi/company . Search evidence: current database entries for ABNER and AIRCOMMAND; separate ACE detail record conflicts with database index. No response-byte hashes available from search results.
- MCA access review in the same run: official MCA Master Data Services exposes name/CIN search; official IEPF nodal-officer search says it is based on latest IEPF-2 submitted by companies and carries a non-legal-use disclaimer. MCA searchable databases explicitly are not intended for bulk downloads; avoid high-volume automated interrogation. Official IEPF service index lists IEPF-2, IEPF-4, IEPF-5 and search services. Sources: https://www.mca.gov.in/content/mca/global/hi/mca/master-data/MDS.html ; https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html ; https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html ; acceptable-use terms https://www.mca.gov.in/content/dam/mca/documents/Website_Policies.pdf#page=3 . Retrieval date 18-Dec-2026.
- Importer/workflow check: latest MCA OGD workflow source has a bounded preflight, retry limit, delay and checkpointed candidate process. Latest sync state is `success_noop_all_issuers_checkpointed`: 70/70 existing cohort inputs checkpointed, zero issuer queries in last run, no API errors in checkpointed cohort. This is not a national refresh. The OGD catalogue vintage and underlying 2023-11-03 data cutoff must remain separate. MCA online searchable databases are expressly not a bulk-download route; continue only via authorised OGD/API/catalogue resource access within terms.
- Files changed: new CSE cross-check evidence file and this progress log. In-flight files after commit: none. Next batch: retrieve operative CSE delisting orders/effective dates for the unresolved/conflicting names; then identity-gated MCA CIN/name evidence and primary issuer/security succession records. Do not treat suspension as delisting or infer successor/claim entitlement.


## 18 December 2026 — CSE notice serials 5–8 and site-check regression repair

- Re-fetched GitHub main at parent SHA 7d138f83ed54ddb4175311b502f314eb6be7a09e and inspected recent push workflow state before editing. The VARTA site-check workflow for this SHA failed in `test_optional_analytics_are_denied_until_visitor_accepts`: the test still asserted the removed direct-loader name `loadGoogleAnalytics();` after the consent-gated GTM migration. Failure occurred in Python test step 4; HTML/link, sitemap and browser checks were skipped. GitLab mirror workflow succeeded.
- Corrected the regression test to assert the current intended behavior: default analytics consent denied, GTM container ID GTM-MMQGZ39M, GTM script URL, loader invoked only inside the granted branch, and no obsolete direct GA loader call. This changes test expectations, not visitor consent behavior.
- Expanded CSE 217 evidence from notice serials 1–4 to serials 1–8. New serials 5–8: ALEXCON EXTRUSIONS LTD (11186), ANAND COTSPIN LTD (11095), ANKIT YARNS LTD (11096), ARIHANT THERMOWARE LTD (11274). CSE current index reports De-listed for all four; ANKIT YARNS separate CSE detail page reports trading SUSPENDED, retained as a conflict. ANAND COTSPIN detail page reports CIN NA. No successor, ISIN, claim route or entitlement inferred.
- Official sources retrieved 18-Dec-2026: CSE notice dated 23-Mar-2023, CSE/LD/15801/2023, page 1 https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf ; CSE index https://www.cse-india.com/listi/database/50 (ALEXCON), /100 (ANAND), /80 (ANKIT), /150 (ARIHANT); CSE detail https://www.cse-india.com/listi/company/100. CSE index states data reflect latest information available to Exchange and errors/omissions are regretted.
- MCA/OGD source finding: data.gov.in Company Master Data catalogue metadata says updated 13-Oct-2026 and identifies the MCA RoC-wise resource as open/API-enabled; resource page separately says the data are up to 03-Nov-2023. Catalogue update timestamp is not underlying data cutoff. MCA CDM Company Master Details page presents CAPTCHA before export. Do not automate around CAPTCHA or scrape the MCA portal in bulk. Sources: https://www.data.gov.in/catalog/company-master-data ; https://www.data.gov.in/resource/registrars-companies-roc-wise-company-master-data ; https://mcacdm.nic.in/company-master-details ; https://www.mca.gov.in/content/mca/global/en/foportal/fo-user-registration.html .
- Privacy: keep entity-level CIN/legal name/status evidence only; exclude director/person and investor-level identifiers. Existing importer excludes Registered_Office_Address and DirectorName.
- Files changed in this batch: tools/test_monetisation_launch.py; data/forgotten-shareholders/cse-217-primary-crosscheck-2026-12-18.md; data/forgotten-shareholders/progress-log.md. Parent main SHA: 7d138f83ed54ddb4175311b502f314eb6be7a09e. In-flight files after commit: none. Next: re-run site checks on new head; obtain operative CSE delisting orders and continue actual annual-report reviews. OGD importer remains a 70-name checkpointed candidate resolver, not national ingestion.


## 18 December 2026 — CSE notice serials 9–12 and GTM regression test aligned to live container

- Re-fetched GitHub main before edits. Parent SHA: dd3c1544e834b81145d156d5f71da4c65f895260. Recent main commits included the GTM container correction `dd3c1544e834b81145d156d5f71da4c65f895260`.
- Inspected the failed site-check workflow run 50259736040. Python maintenance test step failed because `tools/test_monetisation_launch.py` still asserted the previous GTM ID `GTM-MMQGZ39M`; the live `analytics.js` on main contains `GTM-MMGQZ39M`. This is a stale test assertion, not a tag runtime failure. The 95-test suite reported one failure; later HTML/link, sitemap and browser steps were skipped. The separate OGD preflight passed in this run.
- Updated only the test assertion to match the exact live GTM container ID. No analytics implementation or consent behavior changed.
- Extended CSE notice cross-check to serials 9–12: ASEAN INDUSTRIAL STRUCTURES LTD (11139), ASHA AGRO INDUSTRIES LTD (11107), ASHOK FASHIONS LTD (11044), ASIA PACIFIC FINANCIAL SERVICES LTD (11050). The CSE 23-Mar-2023 notice and current CSE database index report all four as De-listed; separate CSE company-detail observations report trading SUSPENDED for all four. Preserved all four as conflicting index/detail observations pending operative orders/effective dates.
- Primary sources: CSE notice CSE/LD/15801/2023, 23-Mar-2023, p.1, serials 9–12: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf ; current index https://www.cse-india.com/listi/database/150 and /170; legacy detail https://www.cse-india.com/listi/company/160. Retrieval date 18-Dec-2026. No hashes available from indexed/rendered pages.
- Privacy control: the CSE detail page exposes personal fields in some records; none were copied. No investor-level information collected. No CIN, ISIN, successor, RTA or claim route inferred.
- Files changed: `tools/test_monetisation_launch.py`, `data/forgotten-shareholders/cse-217-primary-crosscheck-2026-12-18.md`, `data/forgotten-shareholders/progress-log.md`. Research and test owner: VARTA continuous-build batch. In-flight files after merge: none. Next batch: re-run site checks on the corrected head; retrieve operative CSE delisting orders and continue independent annual-report/issuer identity evidence.


## 18 December 2026 — CSE notice serials 13–16 cross-check

- Main inspected at `a09dfa194667dcbb7dad12e9eea94688b9e5387c`; push workflows for that commit: VARTA site checks **success** (run 50268106534) and GitLab mirror **success** (run 50268106784). No scheduled resolver run was returned for that SHA.
- Expanded the CSE 217-company notice cross-check from 12 to 16 entries. Notice serials 13–16: ATMA STEELS LTD (11034), AURANGABAD PAPER MILLS LTD (11115), B C L FINANCIAL SERVICES LTD (12051), B T W INDUSTRIES LTD (12031).
- Current CSE database index observations retrieved 18-Dec-2026 show De-listed for all four. Listing dates shown by CSE: ATMA 1990-11-29; AURANGABAD 1991-03-23; B C L FINANCIAL SERVICES 1994-12-29; B T W INDUSTRIES 1992-09-04. The B T W legacy detail page exposes CIN as NA; no CIN identity is inferred. These are exchange-index observations only; operative delisting orders/effective dates have not been independently retrieved.
- Primary source: CSE Notice CSE/LD/15801/2023 dated 23-Mar-2023, page 1, serials 13–16: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf . Current CSE index: https://www.cse-india.com/listi/database/150 (ATMA); https://www.cse-india.com/listi/database/180 (AURANGABAD); https://www.cse-india.com/listi/database/210 (B C L and B T W). B T W legacy detail: https://www.cse-india.com/listi/company/220 . Retrieval date: 18-Dec-2026. Search-indexed/rendered pages did not provide response bytes for hashing.
- Record accounting: 4 additional notice rows; 4 current index De-listed observations. No company CIN, ISIN, BSE/NSE listing, successor, corporate action, RTA or claim route established in this batch. No suspension/delisting conflict was observed in the surfaced index snippets for these four, but no separate operative order was retrieved; classify as **partial**, not fully lifecycle-verified.
- Privacy: only company-level names, CSE scrips, listing dates, statuses and source references retained. No director/PAN/address or investor-level fields copied.
- Files in this batch: new `data/forgotten-shareholders/cse-217-primary-crosscheck-serials-13-16-2026-12-18.md`; this progress log. Parent main SHA: `a09dfa194667dcbb7dad12e9eea94688b9e5387c`. Research owner: VARTA continuous-build batch. In-flight files after PR merge: none. Next: continue notice serials 17–20 using primary CSE records; separately retrieve operative delisting orders and legal CIN evidence rather than treating index labels as final lifecycle events.


## 18 December 2026 — CSE notice serials 17–20 cross-check

- Re-fetched main before this batch: `05a8e04a24dc49cc3b7338c1a22a045908fcb96e`. The previous commit's push workflows were both successful: VARTA site checks run 50276670642 and GitLab mirror run 50276670675. PR #68 (serials 13–16) is merged into main as this parent commit.
- Cross-checked CSE notice serials 17–20 against the current CSE Company Database. Added: BAGRI MINERALS And CHEMICALS LTD (notice scrip 12056; current index 012056; De-listed; listing date 1995-03-30); BALAJI STEEL TUBES And PIPES LTD (12089; 012089; De-listed; 1994-11-17); BARAR VANSPATI LTD (12090; 012090; De-listed; 1992-02-17); BASERA CEMENTS LTD (12077; 012077; De-listed; 1995-05-23).
- Primary sources: CSE Notice CSE/LD/15801/2023 dated 23-Mar-2023, page 1, serials 17–20: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf ; current CSE database records BAGRI at https://www.cse-india.com/listi/database/200 (also surfaced in /210), BALAJI at https://www.cse-india.com/listi/database/250, BARAR and BASERA at https://www.cse-india.com/listi/database/250. Retrieval date 18-Dec-2026. The CSE database itself warns that information is as per latest data available with the Exchange and errors/omissions are regretted.
- Accounting: 4 notice entries matched to current CSE index names/scrips; 4 index status observations De-listed; 4 listing dates recorded. Issuer-specific operative delisting orders/effective dates were not retrieved. CIN/name histories, ISINs, cross-exchange listing, corporate actions, successors, RTA and official claim routes remain unresolved. Classification: 4 **partial**, not fully lifecycle-verified.
- No suspension-vs-delisting conflict was surfaced for these four in the retrieved index excerpts; absence of a surfaced conflict is not evidence that no other dated exchange record exists. No inference about dissolution, extinguished rights, entitlement or successor security.
- Privacy: only corporate name, exchange scrip, listing date, status and source provenance retained. No director, address, PAN or investor-level data copied. No hashes available from rendered/search-indexed source responses.
- Files changed: new `data/forgotten-shareholders/cse-217-primary-crosscheck-serials-17-20-2026-12-18.md` and this progress log. Parent main SHA: `05a8e04a24dc49cc3b7338c1a22a045908fcb96e`. Owner: VARTA Continuous Build research batch. In-flight files after merge: none. Next: notice serials 21–24; in parallel, retrieve operative CSE delisting orders and MCA CIN/name-history evidence rather than expanding status-only conclusions.


## 18 December 2026 — CSE notice serials 21–24 cross-check

- Re-fetched GitHub main before this batch; parent SHA: `1ffb5b4645c392f0da92af0865f9da53c1476722`. PR #69 (serials 17–20) merged as commit `1ffb5b4645c392f0da92af0865f9da53c1476722`; the PR head site-check run 50277541129 and GitLab mirror run 50277527120 both completed successfully. Previous main site checks run 50276670642 and mirror run 50277483931 completed successfully.
- Expanded the CSE 217-company notice cross-check to serials 21–24: BEMCO JACKS And ALLIED PRODUCTS LTD (12153), BEST BOARDS LTD (12158), BHARATPUR NUTRITIONAL PRODUCTS LTD (14025), BHUTTA PRINTING And ALLIED INDUSTRIES LTD (12081). The 23-Mar-2023 notice page 1 was visually inspected from the original CSE PDF.
- Current CSE database indexed records retrieved 18-Dec-2026 report De-listed for all four and list dates: BEMCO 1986-11-13; BEST BOARDS 1988-02-26; BHARATPUR NUTRITIONAL PRODUCTS 1997-02-26; BHUTTA PRINTING 1994-05-06. CSE database URLs and notice PDF page/row provenance are in the batch evidence file.
- Accounting: 4 notice rows matched to CSE index names/scrips; 4 De-listed index observations; 4 listing dates captured. Operative issuer-specific delisting orders/effective dates: 0/4; CIN/name histories: 0/4; successor and claim route: 0/4. All four classified **partial**, not lifecycle-verified.
- CSE source caveat retained: database says information is as per latest data available to the Exchange and errors/omissions are regretted. Search-rendered pages did not provide response bytes; no hashes are claimed. PDF page 1 visually inspected; no binary hash available.
- Privacy: only company names, CSE scrips, listing dates, statuses and source references retained. No director/address/PAN or investor-level information copied.
- Files: new `data/forgotten-shareholders/cse-217-primary-crosscheck-serials-21-24-2026-12-18.md`; this progress log. Research owner: VARTA Continuous Build batch. In-flight files: this evidence file and progress-log append on isolated branch `research/cse-notice-21-24-20261218`. Next: notice serials 25–28; in parallel, prioritise operative delisting orders and legal CIN/name-history evidence rather than status-only expansion.


## 18 December 2026 — CSE notice serials 25–28 cross-check

- Re-fetched GitHub main before this batch; parent SHA: `8752856f156e7ef5abd6b9dcc86a86d553dc15cc`. No conflicting progress-log update was present at that point.
- Visually inspected page 1 of the original CSE notice CSE/LD/15801/2023 dated 23-Mar-2023 and transcribed serials 25–28: BHUVAN TRIPURA INDUSTRIES LTD (12053), BLUE DIAMOND SECURITIES And FINANCE LTD (12083), BONANZA PHARMACEUTICALS LTD (12021), BOSS TECHNOLOGIES LTD (12218).
- CSE Company Database indexed observations retrieved 18-Dec-2026 report De-listed for all four; listing dates: 1995-01-20, 1995-08-18, 1997-02-26 and 1997-02-26 respectively. Source URLs and caveat are in the batch evidence file.
- Coverage increment: 4 notice rows cross-checked; 4 current De-listed index labels; 4 listing dates. Operative orders/effective dates: 0/4; CIN/name histories: 0/4; successor and claim routes: 0/4. All four remain **partial**, not fully lifecycle-verified.
- No source hashes claimed because rendered/search-indexed pages did not expose reproducible response bytes. No investor-level or personal data collected.
- Files: new `data/forgotten-shareholders/cse-217-primary-crosscheck-serials-25-28-2026-12-18.md` and this progress-log append. Owner: VARTA Continuous Build research batch. Parent main SHA: `8752856f156e7ef5abd6b9dcc86a86d553dc15cc`. Next: serials 29–32, while prioritising operative orders, CIN/name history and legal/security identity evidence over status-only expansion.


## 18 December 2026 — CSE notice serials 45–48 cross-check

- Re-fetched `main` at `f0156bd7e6b01f3501fa2785818f22c02adb3995` before creating this isolated research branch. Latest commit at run start was also inspected with open PRs and Actions runs; the CSE batches for serials 29–44 remain in open PRs #76–#79 and are not part of main. PR #79 site checks, PR validation and GitLab mirror completed successfully; earlier PR branches #76–#78 have stale base snapshots and require reconciliation before merge. Main's latest site-check workflow run 50344073452 completed successfully for `f0156bd7e6b01f3501fa2785818f22c02adb3995`.
- Cross-checked notice serials 45–48 against the original CSE notice CSE/LD/15801/2023 dated 23-Mar-2023, page 2, and current CSE Company Database records: EIDER INFOTECH LTD (15205), ELEGANT PHARMACEUTICALS LTD (15210), ELITE APPLIANCES LTD (15052), EPIC ENZYMES PHARMACEUTICAL And INDST. CHEM. LTD (15058).
- Current CSE index observations: 4/4 De-listed; listing dates captured for all four (1997-02-26, 1993-05-28, 1997-02-26, 1997-02-26 respectively). These are index observations only; operative issuer-specific orders/effective dates were not retrieved. All four are **partial**, not lifecycle-verified.
- Sources retrieved 18-Dec-2026: notice PDF https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf (p.2, serials 45–48); CSE database /580 https://www.cse-india.com/listi/database/580; /590 https://www.cse-india.com/listi/database/590; /600 https://www.cse-india.com/listi/database/600; /610 https://www.cse-india.com/listi/database/610. The CSE database warns its data reflect the latest information available to the Exchange and errors/omissions are regretted.
- Coverage increment: 4 notice rows matched, 4 De-listed index labels, 4 listing dates. Operative delisting orders/effective dates 0/4; CIN/name histories 0/4; ISIN/security lifecycle 0/4; successor mappings 0/4; corporate-action chain 0/4; issuer-specific IEPF filing confirmation 0/4; official claim routes 0/4. No inference of entitlement or dissolution.
- Privacy: only company-level names, scrips, listing dates, status and source references retained. No personal/investor-level fields copied. No hashes claimed because the search-rendered records did not expose source bytes.
- Files: new `data/forgotten-shareholders/research/cse-217-primary-crosscheck-serials-45-48-2026-12-18.md` and this progress-log append. Research owner: VARTA Continuous Build batch. Branch: `research/cse-notice-45-48-20261218`. Parent main SHA: `f0156bd7e6b01f3501fa2785818f22c02adb3995`. Next batch: serials 49–52, while prioritising operative orders and identity-resolved issuer evidence instead of relying only on index labels.
- In-flight: this isolated branch only; no device-local draft is authoritative. GitHub `main` remains the cross-device handoff point; local edits sync only after push.


## 18 December 2026 — primary cross-exchange lifecycle evidence: Eider Infotech and Elite Appliances

- Follow-up source research materially improved the serials 45–48 batch. Primary NSE records establish an Eider Infotech NSE lifecycle: listing effective 12-Mar-1997; suspension effective 12-Apr-2000; revocation effective 26-Apr-2000 after compliance redressal; a separate later suspension effective 27-Jun-2002; and delisting effective 24-Mar-2017. NSE's 08-Mar-2017 letter NSE/LIST/106712 and 06-Mar-2017 circular NSE/CML/34323 explicitly document the later suspension and delisting. NSE's 29-Mar-2000 and 25-Apr-2000 press releases document the first suspension and its revocation.
- NSE circular identifies Eider Infotech Limited with symbol EIDERTELE. NSE's 25-Apr-2000 press release describes it as formerly Eider Telecom Limited; exact CIN and legal name-change certificate/date remain unresolved. The SEBI order dated 15-Jan-2009 corroborates multi-exchange listing at the time of investigation and the 2000 suspension interval, but is not itself an issuer delisting order.
- Separate primary DSE register records Elite Appliances Ltd, DSE file no. 6897, delisted 08-Mar-2004 (register row 533). Do not equate DSE file 6897 with CSE scrip 15052 without CIN/ISIN/share-class bridge.
- Sources retrieved 18-Dec-2026: NSE 29-Mar-2000 https://nsearchives.nseindia.com/content/press/29032000.pdf ; NSE 25-Apr-2000 https://nsearchives.nseindia.com/content/press/25042000.pdf ; NSE letter NSE/LIST/106712 dated 08-Mar-2017 https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Eider%20Infotech%20Limited.pdf ; NSE circular NSE/CML/34323 dated 06-Mar-2017 https://nsearchives.nseindia.com/content/circulars/CML34323.pdf ; SEBI order WTM/TCN/166/ID3/JAN/2009 dated 15-Jan-2009 https://www.sebi.gov.in/sebi_data/attachdocs/1290409415115.pdf ; DSE delisted-company register https://www.dseindia.org.in/delisting.pdf (row 533, PDF page 12).
- Files: new `data/forgotten-shareholders/research/issuer-lifecycle-eider-infotech-elite-appliances-2026-12-18.md` plus this progress-log append on branch `research/cse-notice-45-48-20261218`. This is a primary-source event-chain increment, not a complete wealth-chain or successor mapping.
