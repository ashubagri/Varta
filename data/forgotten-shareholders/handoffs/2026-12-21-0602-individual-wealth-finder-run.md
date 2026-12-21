# Individual Wealth Finder — 21 December 2026 06:02 IST automation handoff

**Priority:** Individual Wealth Finder only. Do not advance unrelated VARTA features, case dossiers, research, SEO/analytics, automation or cosmetic work before acceptance.
**Repository:** https://github.com/ashubagri/Varta
**Main SHA at handoff preparation:** `b4698a2c868c55f1b45387c52b6cfc7ff11c0b70`

## Repository inspection

- Re-fetched latest main at the start of this run and inspected recent commits, repository metadata, open PRs and workflow runs.
- Repository is public; default branch is `main`; connected GitHub permissions include push/admin.
- Latest main at start was `8919adcbe30ab3587d6ee695adbcb2836f6f5422`.
- Open PR search returned the existing unrelated queue (including #120, #118, #98, #90, #89, #83, #81, #80, #79, #78 and others). No PR was merged, closed or edited.
- Current Finder page, Forgotten Shareholders page, IEPF issuer workqueue, data model, release-gate report and existing Finder tests were inspected.
- Exact push workflows for starting SHA `8919adc`: live Finder acceptance run 50695568118 success; site checks 50695568189 success; GitLab mirror 50695568215 success.
- The current page has local-only optional clue fields and only searches public issuer-name evidence. It does not perform personal investor matching. The issuer filing index contains many not-yet-verified workqueue rows; it is not a completed source adapter.

## Work committed during this run

1. `tools/fixtures/individual-wealth-finder-synthetic-scenarios.json`
   - Added 14 synthetic scenario descriptions: exact company name, name variant, father/husband distinction, old address, joint holders, common-name collision, former company name/merger, physical folio, IEPF transfer, issuer-held unpaid dividend, demat hand-off, missing/restricted source, false-positive candidate and deceased/legal-heir route.
   - Uses synthetic-only placeholders; no real investor identifiers or personal records.
2. `tools/test_individual_wealth_finder_synthetic_scenarios.py`
   - Added six unittest checks for scenario completeness/uniqueness, required behavior and verification-route fields, sensitive-key exclusions, father/husband distinction, missing/restricted semantics and official hand-off categories.
   - This is a fixture-catalogue/schema test, **not** an end-to-end test of actual UI matching or external official services. Do not overstate it.

Commit sequence:
- Starting main: `8919adcbe30ab3587d6ee695adbcb2836f6f5422`
- Fixture catalogue commit: `1072f41e8ada569e09bbf53d4422e14965f77154`
- Test commit / latest main observed after writes: `b4698a2c868c55f1b45387c52b6cfc7ff11c0b70`

## Workflow status

A push-event workflow lookup for `b4698a2c868c55f1b45387c52b6cfc7ff11c0b70` returned an empty list at the time checked. This is **not** evidence that tests passed. The latest successful Finder/site/mirror runs remain those for parent SHA `8919adc`; the new Python test has not yet been shown to execute in CI.

## Official-source research refreshed 21-Dec-2026

- MCA IEPF related-services directory: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html — lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5 and the Search Unclaimed/Unpaid Amount and Shares service.
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html — distinguishes IEPF-2 (unclaimed/unpaid amounts), IEPF-4 (shares transferred and information on shares/unpaid dividend not transferred) and IEPF-5 (claim application). It notes investor-wise Excel attachments in company filing workflows.
- MCA CDM dataset framework PDF, OCR vintage 20-Nov-2026: https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf — classifies IEPF-2 corporate compliance master, IEPF-1 remittance details, IEPF-4 investor-wise share transaction details and IEPF-5 claims/e-verification datasets as CAT-3 restricted. IEPF-4 description includes personal names, addresses, PAN/Aadhaar/passport and folio/DP identifiers. This is a strong reason not to mirror raw dataset records. Use only the lawful public service interface and genuinely public issuer disclosures.
- MCA IEPF-5 instruction kit: https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-5-20240718.pdf — claimant process includes MCA login, submission, SRN and document dispatch/verification steps. VARTA must not submit or act for the claimant.
- MCA legacy MCA21 help: https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf — describes older name/father-husband/folio search combinations; treat as legacy guidance and confirm current live portal fields before giving exact field instructions.
- IEPFA official information/search entry: https://iepfa.gov.in/login — personal investor verification remains on official services.
- MCA nodal officer directory: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html — directory disclaimer says details are based on latest IEPF-2 filed by companies and should be verified with the company.

## Acceptance status

**NOT ACCEPTED.** Existing live workflows pass for parent SHA `8919adc`, and the 14-case synthetic catalogue/schema checks have been committed, but they are not yet executed in CI and do not prove the UI implements all scenarios. Outstanding:
1. Get the new test file executed by full unittest discovery on exact latest main SHA; if no push workflow is triggered, inspect workflow configuration and use only an existing supported CI route.
2. Implement true scenario-level behavior tests (not just catalogue schema), especially father/husband relation semantics, old-address privacy, joint holders, physical folio, IEPF, unpaid dividend, demat, missing/restricted data, false positives and deceased/legal-heir route.
3. Build dataset-level source coverage/freshness ledger with actual denominators and dates. The 39-register count is not a national issuer denominator.
4. Verify historical issuer/security/successor paths with primary evidence and preserve conflicts.
5. Complete independent privacy/accessibility validation and final mobile/desktop post-deployment acceptance against exact main SHA.
6. User acceptance remains pending.

## Next action

Fetch latest main again before any further edit. First ensure the new fixture-catalogue test executes in the repository's full unittest workflow. Then build genuine scenario behavior tests and the public-source coverage ledger in Finder-owned files only. Preserve all unrelated PRs and workstreams. Do not contact registrars, email, submit forms or make representations.
