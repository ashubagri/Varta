# National issuer master import runbook

Last reviewed: 18 December 2026

## Official source

- Publisher: Ministry of Corporate Affairs via Government of India's Open Government Data (OGD) Platform.
- Catalogue: https://data.gov.in/catalog/company-master-data
- Resource ID: `4dbe5667-7b6b-41d7-82af-211562424d9a`
- API endpoint: `https://api.data.gov.in/resource/4dbe5667-7b6b-41d7-82af-211562424d9a`
- Authentication: OGD API key. The key is obtained by registering with data.gov.in; do not place it in this repository or in client-side source code.
- Published resource fields include CIN, company name/status, listing status, registration date, registered state, ROC, company category/sub-category/class, authorised and paid-up capital, NIC code and industrial classification.
- Catalogue page reports the resource as updated 13-Oct-2026 when checked for this release. Re-check catalogue metadata on every import.

## Additional official MCA dataset framework leads — checked 16 December 2026

MCA's Corporate Data Management portal exposes a November 2026 Data Framework workbook/PDF. Its taxonomy identifies several relevant sources beyond the current OGD company-master snapshot:

- **Name Reservation & Name Change Dataset** — MCA-21, **Open Access (CAT-1)** (row 20). High-priority official source for historical legal-name/CIN continuity. Verify the actual download route, fields and licence before ingesting.
- **Share Capital Alteration Dataset** — MCA-21, **Open Access (CAT-1)** (row 23). The framework describes changes to authorised/issued/subscribed/paid-up capital, share number/class, face value, increase/reduction/consolidation/subdivision/reclassification and issue/allotment information. This is directly relevant to reconstructing corporate capital events, but each rights/bonus/split event still needs its specific filed notice, effective date and shareholder eligibility evidence. The dataset's existence does not establish individual allotment.
- **Company Conversion / Status Change Dataset** — MCA-21, **Open Access (CAT-1)** (row 22); potentially useful as a separate legal-form/status timeline.
- **Strike-off / Restoration Dataset** — MCA-21, **Open Access (CAT-1)** (row 50). Use only as a separate legal-status event layer; strike-off/restoration is not exchange delisting.
- **Merger / Amalgamation / Arrangement Dataset** — MCA-21, **Registered Access (CAT-2)** (row 52); **Share Capital Reduction** (row 28) and **Buy-back of Securities** (row 29) are also CAT-2. These are not open anonymous bulk sources. Use only through an authorised registered route; otherwise mark access-limited and rely on public NCLT/issuer/exchange orders.
- **Securities Allotment** (row 24), **Shareholding & Members** (row 25) and **Share Transfer / Transmission** (row 27) are Restricted Access (CAT-3). Do not seek, ingest or republish investor/allottee-level records. IEPF-2 and investor-wise IEPF-4 are also CAT-3.

Official framework document: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf
Official MCA CDM portal: https://www.mcacdm.nic.in/company-master-details

The OGD RoC-wise company-master resource page advertises a catalogue update date of 13-Oct-2026, but the resource page itself states the underlying data are up to **03-Nov-2023**. These dates are different. Do not use the catalogue update timestamp as the data vintage or describe this snapshot as current live MCA master data. Store the API response's own `updated_date` (when supplied), retrieval timestamp, resource ID, request window, response total/count and raw-file hash independently.

The OGD API is reachable for authenticated preflight and bounded name-query requests from GitHub Actions: preflight passed in run 50233692202, and run 50084914535 queried one issuer. This does **not** validate full national pagination or import the 5,825,126-row framework volume. MCA's 20-Nov-2026 Data Framework classifies the Company Master Dataset (row 18) as Open Access (CAT-1), with a framework catalogue volume of 5,825,126; this is metadata, not an imported-row count or a guaranteed current snapshot. The CDM Company Master page visibly presents a CAPTCHA and an Export Data control. Do not bypass CAPTCHA. The next lawful route is a human-authorised export or a bounded, documented OGD API pagination probe, followed by schema, offset/total, licence, privacy-field and hash validation. Until a full file is actually obtained and validated, the national import remains incomplete and no national coverage may be claimed.

## Browser importer

Use `company-data-import.html`. The OGD panel requests a bounded page (1,000 / 2,000 / 5,000 rows) and downloads a CSV batch. It advances the offset after a successful response. The key is held only in the page's input and is not saved to local storage, transmitted to VARTA, or written to GitHub.

If browser CORS blocks the API call, download the official CSV/ZIP from the OGD catalogue and use the CSV mapping panel. Do not proxy the key through GitHub Pages, a public JavaScript file, a public issue, or this chat.

## Import procedure

1. Read the OGD catalogue's current metadata and licence terms.
2. Fetch a bounded batch. Record the resource ID, offset, returned count, API total, retrieval timestamp and catalogue update date in the import log.
3. Save the untouched source batch locally. Never overwrite the raw source file with a transformed file.
4. Map the official fields in the CSV importer and download the review CSV.
5. Validate CIN format, duplicates, blank identifiers, company/LLP distinction, row counts, date parsing and capital fields.
6. Compare duplicate CINs across batches. A changed company name/status is a new observation, not a new company identity.
7. Preserve snapshot date. Do not overwrite prior snapshots; append a dated import record.
8. Only publish reviewed corporate-level fields. Exclude any personal data if present in an unexpected source column.
9. Keep legal name changes, mergers, demergers and successor links in the separate event ledger with their own primary evidence. The master snapshot does not prove historical identity continuity.

## Scale and completeness

The national resource is multi-million-row scale and must be imported in bounded batches. The browser importer is a transfer/CSV preparation utility, not a server-side national synchronisation engine. No national row count is claimed for VARTA until batches have been imported, deduplicated, validated, versioned and reconciled against OGD's reported total. An interrupted batch must resume from the last verified offset; do not skip gaps.

## Legal and evidence limits

- Use the Government Open Data License – India terms shown by OGD for the dataset and retain required attribution.
- A current company-master row does not establish a historical listed security, ISIN, RTA, IEPF filing, unclaimed shares or a person's entitlement.
- MCA Corporate Data Management export interface may require CAPTCHA. Do not bypass it.
- IEPF investor-level data is not part of this public corporate-master workflow.
- Unknown and unavailable values remain unknown; never interpret absence as a negative finding.


## Secure GitHub Actions setup

The repository contains a manual GitHub Actions workflow, `.github/workflows/ogd-company-master-sync.yml`, for the 70-issuer candidate resolver. It does not run without a private key.

1. Open the VARTA repository on GitHub.
2. Go to **Settings → Secrets and variables → Actions → New repository secret**.
3. Set the secret name exactly to `DATA_GOV_IN_API_KEY`.
4. Paste the key into GitHub's secret-value field and save. Do not paste it into a commit, issue, workflow input, public discussion or ChatGPT.
5. Open **Actions → VARTA Government Company Data Sync → Run workflow**.
6. Review the run logs. They must show OGD preflight success before issuer queries begin.

If the secret is absent, the workflow fails visibly with a non-zero exit and does not start the importer. Configure the repository secret through GitHub Settings; never place the key in source files, workflow inputs, issues, logs or chat. The importer uses the official `https://api.data.gov.in/resource/{resource_id}` endpoint; the key is read only from the process environment and is never written to output CSVs.

**Scope warning:** this workflow resolves the existing SEBI 70-issuer starter cohort. It is not the full national company-master import and must not be described as such. A national fuzzy-search index still requires a separate bulk-data ingestion/storage design and validation of the source's current pagination and licensing limits.


## Secure GitHub Actions setup

The repository contains a manual GitHub Actions workflow, `.github/workflows/ogd-company-master-sync.yml`, for the 70-issuer candidate resolver. It does not run without a private key.

1. Open the VARTA repository on GitHub.
2. Go to **Settings → Secrets and variables → Actions → New repository secret**.
3. Set the secret name exactly to `DATA_GOV_IN_API_KEY`.
4. Paste the key into GitHub's secret-value field and save. Do not paste it into a commit, issue, workflow input, public discussion or ChatGPT.
5. Open **Actions → VARTA Government Company Data Sync → Run workflow**.
6. Review the run logs. They must show OGD preflight success before issuer queries begin.

If the secret is absent, the workflow fails visibly with a non-zero exit and does not start the importer. Configure the repository secret through GitHub Settings; never place the key in source files, workflow inputs, issues, logs or chat. The importer uses the official `https://api.data.gov.in/resource/{resource_id}` endpoint; the key is read only from the process environment and is never written to output CSVs.

**Scope warning:** this workflow resolves the existing SEBI 70-issuer starter cohort. It is not the full national company-master import. A national fuzzy-search index still requires a separate bulk-data ingestion/storage design and validation of the source's current pagination and licensing limits.


## 16 December 2026 — verified access boundary for additional MCA datasets

The MCA CDM Data Framework PDF dated 20-Nov-2026 classifies datasets; it does not itself establish that each CAT-1 dataset has a downloadable public bulk file, stable API, published schema, pagination contract or licence suitable for automated ingestion. CAT-1 is an access classification, not proof of a working API. Do not scrape or bypass the CAPTCHA-protected CDM export interface.

| Dataset | Framework row | Class | Safe VARTA use |
|---|---:|---|---|
| Name Reservation & Name Change | 20 | CAT-1 | Identity-history lead only until the actual public resource, schema and licence are obtained. |
| Company Conversion / Status Change | 22 | CAT-1 | Separate legal status timeline; not exchange lifecycle. |
| Share Capital Alteration | 23 | CAT-1 | Aggregate capital-event lead; does not prove individual rights/bonus allotment or eligibility. |
| Strike-off / Restoration | 50 | CAT-1 | Legal entity status only; not exchange delisting or share extinguishment. |
| Merger / Amalgamation / Arrangement | 52 | CAT-2 | Registered access; otherwise rely on public NCLT/issuer/exchange orders. |
| Capital Reduction / Buy-back | 28–29 | CAT-2 | Registered access; require operative public orders/notices for event records. |
| Securities Allotment / Shareholding & Members / Share Transfer | 24–25, 27 | CAT-3 | Exclude investor/allottee-level data from VARTA ingestion. |

The framework's dataset counts are catalogue metadata, not records imported by VARTA. The only documented public bulk/API route currently established in this runbook remains the OGD RoC-wise Company Master resource. Its resource page says the underlying data are up to 03-Nov-2023 although the catalogue update is 13-Oct-2026. Keep catalogue update and data vintage separate.

**Importer implementation gate:** capture (1) exact official resource URL/endpoint, (2) access classification and licence, (3) machine-readable schema/sample, (4) pagination and total semantics, (5) retrieval timestamp and raw-file hash, and (6) a privacy-safe test fixture before coding an importer. If any item is missing, retain a source lead only; do not mark the pipeline restored.

Sources checked 16-Dec-2026: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf ; https://www.mcacdm.nic.in/company-master-details ; https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data ; https://data.gov.in/catalog/company-master-data


### MCA CDM Company Master (framework row 18) — distinct from the OGD snapshot

The 20-Nov-2026 MCA CDM framework separately lists **Company Master Dataset** (row 18) under MCA-21/e-Governance as **Open Access (CAT-1)**, with a catalogue volume of 5,825,126 records. This is framework metadata, not an export retrieved by VARTA and not a verified live record count. The official CDM Company Master Details page currently presents filters and an image CAPTCHA before its Export Data control. No machine-readable endpoint, public schema, pagination contract or downloadable response was verified in this run. Do not automate around, solve, outsource or bypass the CAPTCHA. A human-authorised export may be evaluated only through the portal's ordinary controls and applicable terms; preserve the untouched file, retrieval time and SHA-256 before any transformation. The export may contain corporate registered-office fields; publish only fields necessary for issuer identity and keep personal fields out of the project. This CDM row is a separate source lead and does not replace the older OGD RoC-wise resource or establish that its 03-Nov-2023 data vintage has been refreshed.

Official source checked 16-Dec-2026: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf (row 18); https://www.mcacdm.nic.in/company-master-details


## IEPF dataset privacy boundary — framework checked 17 December 2026

The MCA CDM Data Framework dated 20-Nov-2026 classifies both the **Corporate Entity and Compliance Master (IEPF-2)** (row 1; 57,874 catalogue records) and **Share Transaction Details (IEPF-4)** (row 3; 24,397 catalogue records) as **Restricted Access (CAT-3)**. The IEPF-2 description includes CIN, GLN and company name but also registered-office address, Nodal Officer directory details and regulatory authorisations including DSC, DIN and PAN. Do not infer that IEPF-2 is an open corporate-only dataset from its name or partial description. IEPF-4 is explicitly investor-wise and includes names, addresses, PAN, Aadhaar/passport details, folio/DP identifiers, securities holdings and accrued benefits. Neither raw CAT-3 dataset is an authorised VARTA ingestion source.

VARTA may research the required issuer-level IEPF filing history only from separately published, lawfully accessible issuer, RTA, exchange or IEPFA disclosures that do not expose investor-level fields. Capture the public document URL/title/date/page, issuer/form/year scope, retrieval date and hash; record the exact public evidence class. If an original issuer-level IEPF-2/IEPF-4 filing or filing index is not publicly accessible, mark the check **restricted/inaccessible** or **unresolved**, not “not filed”. Do not copy, transform, aggregate from, or attempt to obtain restricted CAT-3 rows. Aggregate public statistics may be used only when the published source is genuinely aggregate and contains no re-identifiable investor details.

This boundary does not remove the 70 IEPF-2 plus 70 IEPF-4 research checks from the acceptance criteria; it defines lawful evidence routes for those checks. Catalogue counts are metadata, not VARTA records or verification progress.

Official source: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf (rows 1 and 3; accessed 17-Dec-2026).


## 17 December 2026 — workflow cancellation semantics and current checkpoint

The latest inspected run, [50029422833](https://github.com/ashubagri/Varta/actions/runs/50029422833), passed the API-key-presence check and authenticated OGD preflight, but the issuer-query/import step was cancelled before completion. The repository retained a partial 60-row candidate checkpoint for the 70-name SEBI cohort: 1 exact-name candidate, 30 alias-variant candidates, 27 no-match candidates and 2 API-unavailable rows. Ten cohort names are not represented in that partial file. The run manifest reports zero issuer rows processed in that attempt; do not call this a completed 70-company lookup.

A workflow correction in commit `a24c8d459224244ead477e9727eca1b4f2a193da` now distinguishes an explicitly cancelled importer step (`import_cancelled`) from an actual importer failure (`import_failed`). The existing manifest from the cancelled run predates this correction and still carries the generic status label; its `import_outcome` field correctly says `cancelled`.

This workflow is a 70-name candidate resolver, not the national company-master ingestion pipeline. The official OGD resource's catalogue update timestamp (13-Oct-2026) must not be confused with its stated underlying data cutoff (03-Nov-2023). A complete national import remains blocked until a lawful full export is obtained, hashed, validated, deduplicated and reconciled without gaps.

## CSE 217-name MCA OGD candidate resolver — added 18 December 2026

A separate resumable resolver processes the official CSE 23-Mar-2023 217-name notice queue against the same open MCA RoC-wise Company Master Data resource. It is deliberately separate from the SEBI 70-name resolver and writes to cse-217-ogd-company-master-candidates.csv; it does not overwrite the SEBI cohort checkpoint.

- Workflow: .github/workflows/mca-cse-ogd-issuer-research.yml
- Schedule: hourly, plus manual dispatch; it serialises with the existing OGD sync using the same concurrency group.
- Input: cse-217-issuer-research-queue.csv (CSE research ID, historical CSE company name, notice reference and scrip code).
- Output: issuer-level MCA name/CIN/status/capital candidates, source dataset vintage and retrieval timestamp. No registered-office addresses, director names, shareholder names or personal identifiers are exported.
- Resume behaviour: completed exact/alias/no-match candidates are skipped; API-error rows are retried; each issuer checkpoint is saved after processing.
- Evidence boundary: exact/alias name matches are discovery candidates only. They do not establish that the MCA entity is the historical CSE issuer, that a CSE scrip was admitted/delisted on a particular date, that an ISIN is continuous, or that a holder has a claim.
- The first scheduled run after merge will create the first CSE OGD candidate checkpoint. Until that run succeeds, the candidate register is not populated and no match count is claimed.

The OGD source vintage is still the 03-Nov-2023 underlying snapshot despite the 13-Oct-2026 catalogue update. This resolver does not make the source a live national register and does not replace the 70-name SEBI cohort.


## 18 December 2026 — OGD no-op semantics and candidate-count correction

A review of the completed scheduled run [50185349921](https://github.com/ashubagri/Varta/actions/runs/50185349921) and its job log found that the authenticated preflight and importer both exited successfully, but the importer processed **0 issuer rows** because all 70 input IDs were already checkpointed. The workflow nevertheless labelled that run `success` and advanced `last_successful_sync_utc`. It also counted candidate classes only when the CSV changed, causing a no-change run to report zero exact/alias/no-match/API-error rows even though the persisted CSV contained candidates.

This is a workflow-status/reporting defect, not evidence that the OGD API itself failed on that run. The existing importer resume logic correctly skips completed issuer IDs; a no-op must not be presented as a fresh data refresh.

Correction committed on 18-Dec-2026:
- Distinguish `success_noop_all_issuers_checkpointed` from a successful run that actually queried issuer rows.
- Preserve the previous `last_successful_sync_utc` on a no-op.
- Recount exact-name, alias, no-match and API-error rows from the complete persisted candidate CSV on every run, regardless of whether the file changed.
- Add a regression assertion to the offline importer/workflow test suite.
- Correct the CSE workflow's UTC-to-IST schedule comment: cron minute 37 UTC is 13:07 IST, not 07:37 IST.

The 70-name file is a candidate resolver only. The latest observed checkpoint contains 70 rows, but the 2026-10-13 catalogue timestamp is not a current underlying-data vintage; the official resource page states the underlying dataset is only through 03-Nov-2023. The separate national company-master import remains blocked pending a lawful, machine-readable export and verified schema/pagination/terms. The MCA CDM portal currently exposes CAPTCHA-protected export controls; no bypass was attempted. IEPF-2 and investor-wise IEPF-4 datasets are classified CAT-3 restricted in the 20-Nov-2026 MCA framework and are excluded from bulk ingestion.

Sources:
- OGD catalogue: https://www.data.gov.in/catalog/company-master-data
- OGD RoC-wise resource: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
- MCA CDM Data Framework (20-Nov-2026): https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf
- IEPF-2 instruction kit: https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-2-20240718.pdf
- MCA CDM Company Master export page: https://mcacdm.nic.in/company-master-details

Coverage at this checkpoint: 70 SEBI starter-cohort candidate rows; 350 annual-report issuer-year queue and 140 IEPF form checks remain incomplete. No national completion, issuer identity graph completion, exchange lifecycle completion, successor-security verification or entitlement conclusion is claimed.

## 18 December 2026 — correction to no-op status reporting

See `progress-log.md` for the detailed run diagnosis. Run 50185349921 passed the authenticated OGD preflight, but processed zero issuer IDs because the 70-name cohort was already checkpointed. This is a successful no-op, not a fresh source refresh. The workflow correction now records that distinction and counts persisted candidate classes from the full CSV on each run. Do not use the catalogue's 13-Oct-2026 metadata update as the source-data vintage: the resource page states the underlying rows are only through 03-Nov-2023.


## OGD timestamp semantics — corrected 18 December 2026

The API response field `updated_date` is stored as `source_api_updated_at`; it is metadata supplied by the API and is **not** the underlying data coverage cutoff. The OGD resource page separately states that the rows are only up to **03-Nov-2023**. VARTA candidate CSVs now store both fields: `source_api_updated_at` and `source_data_cutoff_as_published`. The latter is the resource-page cutoff observed on 18-Dec-2026 and must be re-checked against the official resource page on every source refresh. Never label the API's 13-Oct-2026 timestamp as the company-data vintage.


## 18 December 2026 — framework access-classification clarification

The MCA CDM framework distinguishes the **Company Master Dataset (CAT-1 Open Access)** from IEPF-2 and investor-wise IEPF-4 (both CAT-3 Restricted Access). The CDM website's CAPTCHA-protected export control is an access gate, not evidence that the dataset itself is CAT-3. VARTA must not bypass CAPTCHA; use an authorised human export or a documented public API path. The OGD RoC-wise resource is a separate stale snapshot with underlying rows only through 03-Nov-2023. Do not conflate the framework's 5,825,126 catalogue-volume metadata with downloaded rows.
