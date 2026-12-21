# Individual Wealth Finder — 21 December 2026, 10:05 IST run handoff

## Priority
Individual Wealth Finder remains the sole VARTA development priority. Do not resume unrelated VARTA features, case studies, research, scheduled automations or cosmetic work before all ten user acceptance criteria are evidenced and accepted. No new automation was created.

## Repository checkpoint at run start
- Repository: https://github.com/ashubagri/Varta
- Default branch: `main`
- Latest main SHA fetched at start and immediately before this handoff: `bfe110ab14ed1219cbd15360aae9db576a13e43f`
- Latest commit message: Record 09:02 Finder priority and current-main verification handoff.
- The repository is public; connected GitHub access confirms push/admin permissions.
- No repository code or existing file was edited in this run; this handoff is additive.
- After this file is committed, its new commit SHA becomes the next main checkpoint. Re-fetch it before further edits.

## Current-main CI verification
For exact commit `bfe110ab14ed1219cbd15360aae9db576a13e43f`, GitHub Actions push runs were fetched directly:
- VARTA site checks — run 50722040120, run number 2334: completed, conclusion **success**.
- Individual Wealth Finder live acceptance — run 50722039836, run number 27: completed, conclusion **success**.
- GitLab mirror — run 50722039807, run number 2732: completed, conclusion **success**.
- No schedule-triggered workflow runs were returned for this commit.
- The live-acceptance workflow success is exact-SHA evidence from GitHub Actions. It does not establish nationwide issuer coverage or private investor-record matching.

Run links:
- https://github.com/ashubagri/Varta/actions/runs/50722040120
- https://github.com/ashubagri/Varta/actions/runs/50722039836
- https://github.com/ashubagri/Varta/actions/runs/50722039807

## Repository inspection
- Read current `individual-wealth-finder.html`, synthetic scenario fixture, scenario test module, `site-checks.yml`, and `MASTER-PROGRESS.md`.
- The 14-row fixture and six tests explicitly describe themselves as scenario-catalogue validation, not actual UI end-to-end matching. Do not overstate these as 14 tested journeys.
- Finder UI searches public issuer-level register rows using a company clue. Holder name, name variants, family relation, former address and certificate clues are deliberately not transmitted or used to match public issuer records. The interface explicitly says personal clues are not matched to private investor records.
- A company-name result is explicitly labelled issuer-level evidence and not proof of ownership or entitlement.
- The result renderer exposes provenance fields when present (source title, publisher/evidence class, publication date, vintage, retrieval/review date, page/row, status, confidence, limitations and source URL).
- The HTML code uses direct public register loading and reports partial/unavailable coverage; exact row counts, freshness denominators and source completeness still require a source-by-source audit.
- `MASTER-PROGRESS.md` contains older unrelated project snapshots and is not yet a concise Finder-only master summary. Do not replace its large contents without fetching the latest blob and reconciling; the dated Finder handoffs remain the reliable detailed execution trail.

## Open PRs and workstream boundaries
- Open PR search returned unrelated PRs including #120 (corporate-action calculator), #118 (case validation), #98 (Nexome dividend), #90/#89 and CSE research PRs, plus Dependabot #40/#41.
- These were inspected and left open, untouched and unmerged.
- Three unrelated issuer-research schedules remain removed/manual-only from prior commits. No unrelated workflow was rerun or edited.
- No registrar was contacted; no email, claim, form submission or representation was made.

## Official-source refresh — 21 December 2026
Fresh MCA official pages were checked on this run:
- MCA IEPF related services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html — lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5, investor search and nodal-officer lookup.
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html — defines IEPF-2 as unclaimed/unpaid amounts and nodal officer details; IEPF-4 as shares transferred and information on shares/unclaimed or unpaid dividend not transferred; IEPF-5 as investor claim application and e-verification.
- MCA nodal-officer directory: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html — states results are based on the latest IEPF-2 submitted and cannot be used for legal purposes; claimant should verify with the company.
- MCA IEPF services instruction-kit index: https://www.mca.gov.in/content/mca/global/en/help-faq/e-filing-help-kits/company-efilings/iepf-services.html — IEPF-4 and IEPF-5 instruction kits listed with upload date 7-Oct-2025.
- MCA General Circular 07/2024: https://www.mca.gov.in/bin/dms/getdocument?mds=HUMO%252BJ649ilkfBF%252Bb%252FTxoQ%253D%253D&type=open — dated 17-Jul-2024; records merger of IEPF-3 into IEPF-4 and IEPF-7 into IEPF-1 in MCA V3.
- MCA help PDF investor-search instructions: https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf#page=45 — describes separate investor name and father/husband name fields, and combinations using investor name + father/husband name or folio number. This is official guidance, not permission to scrape personal records.

## Acceptance status
Previously verified on exact main SHA above:
1. Forgotten Shareholders navigation to Finder, responsive mobile/desktop and live browser workflow: **workflow passed**.
2. Optional clues without forced sensitive identifiers into public requests: **workflow checks passed; continue independent audit**.
3. Public issuer registers: **partial**; no exact complete denominator/freshness inventory yet.
4. Personal investor lookup: **official handoff available; no private investor-record search**.
5. Candidate explanation/provenance and non-ownership disclaimer: **present in source; scenario-level coverage still limited**.
6. Historical issuer/successor primary-evidence links: **not yet comprehensively verified**.
7. Holding/dividend/IEPF/physical/demat routes: **present as distinct guidance; deeper UI scenario tests pending**.
8. Privacy and synthetic tests: **catalogue/privacy checks exist; independent review and telemetry/request audit still required**.
9. CI/live browser: **all three workflows passed for bfe110a**; this is a verified current-main checkpoint.
10. Handoff: this file will be committed additively; fetch the resulting commit SHA after creation.

## Next action
Build a true browser-driven UI scenario matrix from the existing 14 synthetic cases. Test the actual DOM interactions, outgoing requests, URLs, storage, telemetry, result classification, source provenance and official handoff for each case. Then audit every configured public register for exact row count, source title/URL, publisher, publication date, retrieval date, source vintage, page/row locator, evidence class, coverage status and unresolved conflicts. Require primary documents for issuer/successor/security links. Re-fetch latest main before every edit and reconcile concurrent changes; never force-push.

Do not claim exhaustive nationwide discovery, personal investor matching, ownership or entitlement. The 39-register configured count previously reported is not a national issuer denominator.
