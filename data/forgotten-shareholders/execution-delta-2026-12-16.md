# VARTA Forgotten Shareholders — execution delta
**Date:** 16 December 2026 (IST)  
**Repository:** `ashubagri/Varta`

## Work executed in this session

### 1. MCA OGD pipeline retest
- Verified the Ubuntu-runner recovery commit: `8c8e8bedb6c825746a41651eb80240a4263630bd`.
- GitLab mirror for the runner-recovery commit completed successfully: run [49742159286](https://github.com/ashubagri/Varta/actions/runs/49742159286).
- VARTA site checks completed successfully: run [49742159066](https://github.com/ashubagri/Varta/actions/runs/49742159066).
- The actual MCA sync retest **failed**: [run 49742039127](https://github.com/ashubagri/Varta/actions/runs/49742039127).
- Job logs confirm the API secret is configured, DNS resolves, but TCP/TLS to `api.data.gov.in:443` is refused or times out even from Ubuntu. `www.data.gov.in:443` succeeds. The authenticated OGD query was never completed; the importer was skipped.
- The status-manifest commit at the end of that run was also rejected because the remote `main` branch advanced during the job (`fetch first`). This is a separate commit-race issue; the workflow already has a concurrency group, but a push/rebase retry is still needed for status writes after unrelated concurrent commits.
- Conclusion: changing Windows to Ubuntu did not restore API access. This is not evidence of an invalid API key. No fresh company-master data, dataset vintage, raw file hash, or new candidate rows were obtained. Existing 70 rows remain the old starter cohort, not a national MCA import.

### 2. Official-source discovery
- MCA's official OGD resource page advertises the RoC-wise Company Master resource with monthly granularity and fields including CIN and CompanyName. The page says the underlying data is only up to **03-Nov-2023**; its catalogue update date of **13-Oct-2026** must not be mistaken for the underlying data vintage: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data
- MCA's official STK-7 archive search listing advertises a 07-Dec-2026 ROC-C-PACE batch described as 1,210 companies across 31 states. The landing page is not retrievable by the current page reader, so no file bytes, SHA-256, row count or CIN validation were obtained: https://www.mca.gov.in/content/mca/global/en/data-and-reports/rd-roc-info/companies-struck-roc.html
- The MCA homepage reports 4,938 company strike-offs in November 2026 and 2,223,344 active companies as of 30-Nov-2026. These are aggregate KPIs only, not issuer-level records: https://www.mca.gov.in/

## Current cohort and work queues
- 70-name starter cohort: 1 exact-name candidate, 34 alias candidates, 35 unresolved no-match candidates. None of these counts is a count of fully verified historical issuer identities.
- Annual-report queue: 350 issuer-periods; 10 reviewed, 5 access-restricted, 335 not yet checked (per current work log snapshot).
- IEPF index: 140 issuer/form checks; no new original issuer-specific IEPF-2/IEPF-4 filing evidence was added in this session.
- No investor-wise IEPF-4 data was accessed or published.

## Immediate next steps
1. Replace the OGD API dependency with a permitted acquisition route: retrieve the official catalogue ZIP/resource through its public download path or use a human-completed CAPTCHA export where required; preserve raw bytes, URL, retrieval time, SHA-256 and data vintage before parsing.
2. Fix the workflow status-manifest push race with a bounded fetch/rebase/retry or a dedicated status branch/commit strategy; do not conceal a failed sync.
3. Continue independent issuer-level BSE/NSE primary-order and identity research while MCA API access is blocked.
4. Keep the 70-company cohort, 350 annual-report checks and 140 IEPF checks explicitly unresolved until primary evidence is captured.

## Evidence and safety boundaries
- A company strike-off is not an exchange delisting.
- A procedural suspension circular is not an issuer-specific suspension order.
- A missing search result is not proof of non-existence or no filing.
- No investor names, folios, PAN/Aadhaar, bank details, addresses, DP IDs or certificate images are included.


## Workflow reliability repair
- Updated `.github/workflows/ogd-company-master-sync.yml` so both the candidate-file commit and the status-manifest commit run `git pull --rebase origin main` before pushing. This addresses the observed non-fast-forward rejection when another commit lands during the scheduled job.
- Commit: `7b4a83576ac43bfd822df14a7fd9e7c88679bd0c`.
- This does not solve the independent OGD API network block. The push-triggered retest must confirm that the status manifest is committed even when the OGD preflight fails.
