# National issuer master import runbook

Last reviewed: 10 December 2026

## Official source

- Publisher: Ministry of Corporate Affairs via Government of India's Open Government Data (OGD) Platform.
- Catalogue: https://data.gov.in/catalog/company-master-data
- Resource ID: `4dbe5667-7b6b-41d7-82af-211562424d9a`
- API endpoint: `https://api.data.gov.in/resource/4dbe5667-7b6b-41d7-82af-211562424d9a`
- Authentication: OGD API key. The key is obtained by registering with data.gov.in; do not place it in this repository or in client-side source code.
- Published resource fields include CIN, company name/status, listing status, registration date, registered state, ROC, company category/sub-category/class, authorised and paid-up capital, NIC code and industrial classification.
- Catalogue page reports the resource as updated 13-Oct-2026 when checked for this release. Re-check catalogue metadata on every import.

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

If the secret is absent, the workflow now reports a safe skip and does not fail or start a partial import. The importer uses the official `https://api.data.gov.in/resource/{resource_id}` endpoint; the key is read only from the process environment and is never written to output CSVs.

**Scope warning:** this workflow resolves the existing SEBI 70-issuer starter cohort. It is not the full national company-master import and must not be described as such. A national fuzzy-search index still requires a separate bulk-data ingestion/storage design and validation of the source's current pagination and licensing limits.


## Secure GitHub Actions setup

The repository contains a manual GitHub Actions workflow, `.github/workflows/ogd-company-master-sync.yml`, for the 70-issuer candidate resolver. It does not run without a private key.

1. Open the VARTA repository on GitHub.
2. Go to **Settings → Secrets and variables → Actions → New repository secret**.
3. Set the secret name exactly to `DATA_GOV_IN_API_KEY`.
4. Paste the key into GitHub's secret-value field and save. Do not paste it into a commit, issue, workflow input, public discussion or ChatGPT.
5. Open **Actions → VARTA Government Company Data Sync → Run workflow**.
6. Review the run logs. They must show OGD preflight success before issuer queries begin.

If the secret is absent, the workflow reports a safe skip and does not start a partial import. The importer uses the official `https://api.data.gov.in/resource/{resource_id}` endpoint; the key is read only from the process environment and is never written to output CSVs.

**Scope warning:** this workflow resolves the existing SEBI 70-issuer starter cohort. It is not the full national company-master import. A national fuzzy-search index still requires a separate bulk-data ingestion/storage design and validation of the source's current pagination and licensing limits.
