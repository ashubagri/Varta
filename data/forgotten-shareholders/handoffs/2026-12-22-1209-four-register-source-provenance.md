# Individual Wealth Finder — four-register source-provenance remediation

Date: 2026-12-22 12:09 IST  
Repository: https://github.com/ashubagri/Varta  
Main before handoff: `cf4dd340aa2228b464f6e2fbf7b7bf9a318acfe1`

## Work completed in this batch

Added a four-register source-provenance audit and corrected a source-field classification error in the existing 39-register profile.

Files changed:
- Added `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv`.
- Updated `data/forgotten-shareholders/individual-wealth-finder-register-provenance-field-profile-2026-12-22.csv`.
- This handoff.

## Evidence and corrections

1. `sebi-vanishing-notice-1999.csv` — 70 rows each contain the official SEBI public-notice URL in a generic column named `source`. The prior field profiler only searched URL-named columns and incorrectly marked the register as having no URL. Corrected the profile to record 70/70 URL-bearing rows and the SEBI publisher relationship. Official source: https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html (notice date 14-Sep-1999; checked 22-Dec-2026). The notice is a show-cause/public-notice lead, not proof of fraud, current listing, ownership or entitlement.

2. `company-identity-aliases.csv` — 84 rows are mixed lineage. The 70 original notice-name entries cross-reference the SEBI notice cohort; 14 additional candidate/variant rows do not inherit that primary source as proof of alias/legal identity. They remain unverified pending row-specific MCA, issuer or exchange evidence. The generic `evidence_source` field is descriptive, not a direct URL.

3. `ogd-company-master-candidates.csv` — 70 candidate rows identify the Ministry of Corporate Affairs RoC-wise Company Master Data resource. Official resource: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data. OGD resource page publication date 24-Apr-2024; updated 13-Oct-2026; underlying data cutoff 03-Nov-2023. These are candidate legal-entity matches, not confirmed listed-security lineage.

4. `cse-217-ogd-company-master-candidates.csv` — 228 mixed candidate rows reference the same MCA/OGD resource UUID `4dbe5667-7b6b-41d7-82af-211562424d9a`. The CSE historical name/scrip cohort is separately sourced to the Calcutta Stock Exchange notice dated 23-Mar-2023: https://www.cse-india.com/upload/cse_notice/NOTICE_FOR_217_DELISTED_COMPANIES.pdf. 228 rows are not 228 unique issuers; repeated/ambiguous MCA candidates remain unmerged. The MCA dataset cutoff is 03-Nov-2023, despite the resource update on 13-Oct-2026.

All four records explicitly keep unique issuer count as NOT_DERIVED and state access, vintage and identity limitations. No investor-personal data was copied. The audit is dataset-level provenance remediation, not completion of gate A for all 39 registers.

## Workflow and deployment status

At the time of this handoff:
- Prior main `774ac05a31c5e3d3fc34eb2c5206724912426dc0`: site checks, Individual Wealth Finder live acceptance and GitLab mirror all passed.
- Audit commit `f16b58bb3362a74785cc814c5f34a07fa30e126c`: site checks run 50992469932, live acceptance run 50992469837 and GitLab mirror run 50992469804 were queued when checked.
- Profile correction commit `cf4dd340aa2228b464f6e2fbf7b7bf9a318acfe1`: no push workflow result had yet been returned at check time.
- No runtime behavior changed in this batch; no new test result is claimed. Re-fetch workflows for the final handoff SHA before treating checks or Pages deployment as passed.

## Open release gates

- Gate A: only four register provenance entries advanced here. The other 35 still need source-by-source title, publisher, source-vintage, retrieval, row/page evidence, counts, grain, missingness, freshness, access and coverage limitations.
- Gate B: primary issuer/security lineage conflicts remain open or quarantined (including Suven/Cohance, ACC, selected ISIN continuity and exchange status/date discrepancies).
- Gate C/D: full guided-UI synthetic matrix and privacy, false-positive, security and accessibility evidence still require exact-final-SHA verification.
- Gate E: genuinely independent human reviewer sign-off remains outstanding. The reviewer must inspect the deployed exact SHA and publish written findings; internal tests do not qualify.
- Gate F: exact latest-main site checks, Pages deployment and live desktop/mobile acceptance remain pending for the final handoff SHA.
- Gate G: final acceptance report and explicit user acceptance remain open.
- Gate H: product boundary remains public issuer-evidence discovery plus official verification guidance, not exhaustive nationwide personal-investor search.

## Next action

Re-fetch current main and the exact-SHA workflow results. Continue the 39-register provenance audit, prioritising the 336/352 issuer-year coverage rows without document URLs, the 68/71 RTA directory rows without source URLs, and the 136/164 IEPF index rows lacking record-specific disclosure source/title evidence. Do not infer unique issuers or invent missing sources.
