# Execution delta — 18 December 2026: OGD pipeline and IEPF access audit

## Scope and method

Re-fetched the public repository's `main` branch and inspected the current OGD importer, its offline tests, the hourly sync workflow, the OGD status manifest, the IEPF public-search notes and the latest available GitHub Actions run. Separately checked current official MCA, IEPF and MCA Corporate Data Management pages. This is a source-access and pipeline validation checkpoint, not a claim that issuer research coverage is complete.

## OGD importer / workflow diagnosis

- Repository: https://github.com/ashubagri/Varta
- Branch head inspected: `ea250aca9bb61d8bc15be902e2c4fa81a1e407a2`
- Workflow: `.github/workflows/ogd-company-master-sync.yml`
- Latest OGD workflow run found in the Actions run collection: https://github.com/ashubagri/Varta/actions/runs/50185349921
- Run created: 17-Dec-2026 23:40:57 UTC; job conclusion: **success**.
- The job-step summary reports success for importer compilation/help validation, secret-presence check, official-host reachability diagnostics, authenticated OGD preflight, the cohort query, status recording and race-safe checkpoint commit. The secret-presence step passed; the missing-secret failure step was skipped.
- The committed `ogd-sync-status.json` reports 70 candidate rows, 70 previously checkpointed issuer rows, and zero issuer rows processed in that run because the checkpoint was already complete. This is a successful no-op refresh, not a newly completed 70-issuer research batch.
- The workflow's actual scope remains the 70-name SEBI 1999 starter cohort. It is not the national company master import and does not prove former-name history, historical exchange admission, ISIN continuity, IEPF filing or entitlement.
- The latest recorded OGD resource vintage in the status manifest is 13-Oct-2026; retrieval observation is separately recorded. The public OGD catalogue page also displays an update date of 13-Oct-2026.

### Diagnosis

No current failing OGD importer run was found in the latest available run record. The scheduled workflow is active and the latest inspected execution succeeded. The remaining pipeline limitation is scope and refresh semantics: it has completed the existing starter-name checkpoint but has not expanded or imported the national issuer universe. No importer code change is justified by this run's evidence. Do not describe the importer as failing without a newer failed execution and its redacted job log.

## Official IEPF-2 search route — verified access boundary

1. MCA's current IEPF-related services page links to IEPF-2, IEPF-4, investor unclaimed/unpaid search and the nodal-officer search: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
2. The official nodal/deputy nodal search page states that its results are based on the latest IEPF-2 submitted by companies and expressly warns that the output is not for legal use and should be verified with the concerned company's nodal officer: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html
3. The IEPF-2 instruction kit (dated 18-Jul-2024) says the form is filed by a company/bank and that investor-wise details are attached. Its access instructions require a registered MCA business user and signing authority/DSC; the filing workflow is not an unrestricted bulk-download interface: https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-2-20240718.pdf
4. MCA's 20-Nov-2026 data framework classifies the internal IEPF-2 Corporate Entity and Compliance Master and IEPF-4 Share Transaction Details datasets as Restricted Access (CAT-3). The IEPF-4 description expressly includes investor names, addresses, PAN/Aadhaar/passport and folio/DP identifiers: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf
5. The same MCA framework lists the Company Master Dataset as Open Access (CAT-1), with a stated count of 5,825,126. The OGD catalogue separately exposes the RoC-wise Company Master Data resource and its API/download route: https://www.data.gov.in/catalog/company-master-data and https://www.data.gov.in/resource/registrars-companies-roc-wise-company-master-data

### Operational result

- No issuer-specific IEPF-2 search was submitted in this audit; therefore no filing/result count is added and no issuer row is promoted to verified.
- Continue individual, identity-gated lookups through MCA's public search interface where the page permits ordinary lawful use. Record the exact legal name/CIN, query date, visible result metadata and disclaimer. A no-result, CAPTCHA, timeout or unavailable interface is not evidence of non-filing.
- Do not automate CAPTCHA interaction, bulk-scrape the public interface, or access restricted IEPF-2/IEPF-4 datasets. Do not download, parse or republish investor-wise attachments. Public VARTA records remain issuer-level and aggregate only.
- Annual-report inspection remains a separate evidence stream. An IEPF-2 nodal-officer search result is not an annual-report review or original filing receipt.

## Coverage and quality controls carried forward

- The 350 issuer-year annual-report queue and 140 IEPF form-check queue remain workqueues, not completed counts. Preserve the row-level state in the existing registers; do not convert unchecked or inaccessible into “not filed”.
- Keep legal issuer identity (CIN and exact legal-name events), exchange security lifecycle, ISIN/security identity, corporate actions, RTA appointment and IEPF filing as separate evidence dimensions.
- Only map an old security to a successor when an operative scheme/order or issuer/exchange/depository/RTA primary source supports the mapping.
- Preserve source title, URL, publication/effective date, retrieval date, page/row and source hash where a document is actually downloaded.
- Public data must exclude investor names, folios, PAN/Aadhaar, bank details, addresses, DP/client IDs, signatures, OTPs and investor-wise IEPF-4 material.

## Sources checked on 18-Dec-2026

| Source | What it establishes | Limitation |
|---|---|---|
| MCA IEPF-related services | Official filing/search entry points | Link presence is not an issuer-specific filing result |
| MCA nodal officer search | Latest-IEPF-2-based issuer/nodal search and its disclaimer | No issuer query submitted in this audit |
| IEPF-2 instruction kit, 18-Jul-2024 | Filing purpose, business-user/DSC process and investor-wise attachment requirement | Does not expose issuer filing history for bulk extraction |
| MCA CDM dataset framework, 20-Nov-2026 | IEPF-2/IEPF-4 CAT-3 classification; company master CAT-1 | Dataset classification is not itself a public search result |
| OGD Company Master catalogue/resource | Official periodic company master dataset and resource route | Dataset vintage is 13-Oct-2026, not a live legal-register lookup |
| GitHub OGD workflow run 50185349921 | Latest inspected pipeline execution succeeded | Starter cohort only; no new issuer rows processed |

## Batch result

- Issuer-specific new identity records: 0
- Issuer-specific IEPF-2 results: 0 (no issuer query submitted)
- Annual reports newly reviewed: 0
- OGD pipeline runs inspected: 1; latest result successful
- Source/access routes reviewed: 5 official source families plus repository workflow/status
- New files in this checkpoint: this audit note only
- No investor-level personal data accessed or published
