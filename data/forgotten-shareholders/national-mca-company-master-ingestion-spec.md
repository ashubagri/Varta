# National MCA Company Master ingestion — separate pipeline specification

Status: implementation design; authenticated resource-wide pagination is NOT yet validated.
Reviewed: 18 December 2026

## Purpose and separation

This pipeline imports the official national MCA RoC-wise Company Master snapshot as a separate source product. It must not reuse, overwrite, or expand the 70-name SEBI candidate resolver's CSV/checkpoint. The 70-name resolver remains a targeted candidate lookup. This pipeline is a source snapshot ingest, not a historical listed-security register.

Official source:
- OGD catalogue: https://data.gov.in/catalog/company-master-data
- Resource page: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
- Resource ID: `4dbe5667-7b6b-41d7-82af-211562424d9a`
- API base: `https://api.data.gov.in/resource/4dbe5667-7b6b-41d7-82af-211562424d9a`
- Publisher: Ministry of Corporate Affairs, Government of India.
- The resource page says its underlying data are up to 03-Nov-2023. The catalogue shows an update date of 13-Oct-2026. These are different facts; never call this a live December-2026 company register.
- OGD resource fields include CIN, CompanyName, CompanyStatus, Listingstatus, company class/category/subcategory, authorised/paid-up capital, registration date, ROC, state and NIC/industrial classification.

## What is known versus what remains to be proven

| Item | Evidence state | Gate |
|---|---|---|
| Official OGD resource and resource ID | Verified on official catalogue/resource pages | Passed |
| API key authentication | Existing 70-name workflow has authenticated preflight history | Passed only for small requests |
| API pagination parameters | OGD resource documentation elsewhere describes `offset` and `limit`; generic OGD documentation is not proof of this resource's page-size ceiling | Resource-specific probe required |
| API total/count/offset response semantics | Not yet validated on a national page for this resource | Probe required |
| Maximum accepted page size | Not yet verified for this resource | Probe 10, 100, 1,000, 5,000, then 10,000 only if accepted |
| Full row count and complete export | Not yet retrieved | Must not infer from framework catalogue volume |
| Storage and reproducible snapshot | Design below | Must pass before bulk run |
| National historical listed-issuer coverage | Not established by this dataset | Requires exchange archives and historical reconciliation |

The MCA CDM Data Framework dated 20-Nov-2026 lists a Company Master Dataset as CAT-1 Open Access and shows a catalogue volume of 5,825,126. That number is framework catalogue metadata, not an OGD API total, not an imported-row count, and not proof that the OGD snapshot contains that many rows.

## Proposed independent layout

- Importer: `tools/import_ogd_national_company_master.py`
- Workflow: `.github/workflows/ogd-national-company-master-import.yml`
- Run manifest: `data/forgotten-shareholders/national-mca-company-master-manifest.json`
- Curated identity index: generated separately from raw pages; never commit multi-million-row raw payloads to Git.
- Raw pages: stored as workflow artifacts or an explicitly approved durable object store; retain SHA-256 and manifest in Git. Do not assume GitHub Actions artifacts are permanent storage.
- The existing `tools/import_ogd_company_master.py`, its 70-row candidate CSV and scheduled workflow remain independent.

## Probe-first execution sequence

1. Read the official catalogue/resource page at run time and capture title, publisher, update date, data cutoff note, resource ID, access/licence terms and retrieval timestamp.
2. Authenticated request at `offset=0, limit=1`; validate JSON, status, `records` array, response `count`, `offset`, `limit`, `total` (if supplied), and field names. Never print the API key or full request URL.
3. Repeat at offset 0 with progressively larger page sizes (10, 100, 1,000, 5,000, 10,000), stopping at the largest accepted size. A rejected size is a recorded probe result, not a reason to silently shrink and claim the original request succeeded.
4. Fetch a second page at the accepted size. Verify offset advances exactly, first/last row boundaries are consistent, response count matches actual records, and page 1 is not byte-identical to page 0.
5. Re-fetch a small page at a non-zero offset and compare stable row keys to confirm deterministic offset behaviour. Record duplicate CINs rather than silently dropping them.
6. Only after these checks, run a small bounded pilot (e.g. first 2–3 pages) into temporary storage and validate schema, encoding, required CIN, duplicate rates, malformed rows and unexpected personal-data columns.
7. Compare API `total` across page responses. If total is absent or changes during a run, stop and mark the snapshot incomplete; do not manufacture a total from framework metadata.
8. Execute the full snapshot in resumable pages. A page is complete only after the raw response is durably written, flushed, hashed, and its manifest entry atomically committed. Resume from the first missing/unverified offset; never skip a gap.
9. At end, require contiguous offsets from zero to the observed total, expected page counts, sum of page record counts equal to total, unique page offsets, and a final verification page/total check. If the source changes during acquisition, abandon the mixed snapshot and restart under a new snapshot ID.
10. Build a derived CIN-keyed corporate identity index only after raw snapshot validation. Preserve source strings and original raw page references.

## Manifest contract

Each snapshot manifest must include:
- snapshot ID, source title/publisher/resource ID, official catalogue and resource URLs;
- catalogue update date, source-stated data cutoff, retrieval start/end UTC;
- exact API parameters except the secret, accepted page size, page count, API total semantics;
- per page: offset, requested limit, returned count, HTTP status, retrieval timestamp, raw byte length, SHA-256, durable artifact identifier/path;
- schema field list and schema hash; CIN blank/format counts; duplicate CIN counts; malformed row count;
- completeness state: `probe_only`, `pilot_incomplete`, `complete`, `failed`, or `source_changed`;
- explicit limitation that a current master row does not prove historical exchange listing, ISIN/security continuity, delisting, successor, IEPF filing or shareholder entitlement.

The manifest must never contain the API key, registered-office address, director data, investor data, or full raw request URL containing credentials.

## Data minimisation and identity rules

- Retain only corporate identity fields required for issuer matching and source validation. Exclude registered-office addresses and any unexpected personal fields from derived/public outputs.
- CIN is the primary company-level key where present. Do not use name-only joins as legal identity proof.
- Do not discard duplicate CINs or conflicting names/statuses; preserve them as source observations and flag for review.
- Company status and the OGD `Listingstatus` field are not substitutes for BSE/NSE admission, suspension, revocation, compulsory/voluntary delisting, relisting or regional-exchange evidence.
- Do not infer predecessor/successor securities, ISIN continuity, corporate-action entitlement or IEPF status from this master snapshot.
- The OGD resource vintage is stated as 03-Nov-2023; any later catalogue update does not refresh the underlying data cutoff unless the source explicitly says so.

## Failure and stop conditions

Stop the snapshot and preserve the last verified page if any of the following occurs:
- API authentication failure, access denial, rate-limit exhaustion or repeated server/network failure;
- malformed JSON, missing/non-array records, impossible count/offset values, duplicate offsets or gaps;
- page total changes during acquisition;
- schema drift or unexpected personal-data fields;
- a page cannot be durably written and hashed;
- the source licence/access terms cannot be confirmed.

Use bounded exponential backoff and respect `Retry-After`. Never bypass CAPTCHA, access controls, rate limits or source terms. The API key must be a GitHub Actions secret and must never be a workflow input, code constant, artifact, log or chat message.

## Acceptance criteria before calling the national import complete

- [ ] Official resource metadata and licence captured for this run.
- [ ] Authenticated probe passes at offsets 0 and non-zero.
- [ ] Resource-specific maximum page size and response metadata semantics documented.
- [ ] Pilot pages pass schema/privacy/duplicate validation.
- [ ] Every page has raw bytes, SHA-256 and a committed manifest entry.
- [ ] Offsets are contiguous; sum of page counts equals stable API total.
- [ ] Final total/schema recheck passes.
- [ ] Derived index generated without personal/address fields.
- [ ] Snapshot is labelled with 03-Nov-2023 data cutoff unless source proves a newer vintage.
- [ ] UI and status manifest distinguish source snapshot completeness from historical issuer research completeness.

Until all acceptance criteria pass, report only the exact state (`probe_only`, `pilot_incomplete`, etc.). Do not say “national database imported” or “all Indian listed companies covered”.
