# Individual Wealth Finder — run handoff

**Run date:** 21 December 2026, 20:03 IST  
**Repository:** https://github.com/ashubagri/Varta  
**Source of truth:** `main`  
**Pre-edit main SHA:** `732e7350d18b205f5b6860f75cf7737e89441aa9`

## Repository inspection
- Confirmed public repository and default branch `main`; inspected latest commits, open PRs and Actions runs.
- Open PRs observed: #120, #118, #98, #90, #89, #83, #81, #80, #79, #78, #77, #76, #41 and #40. None were modified or merged in this run.
- No Finder application code, data register or prior acceptance report was changed.

## Exact-SHA verification

For `732e7350d18b205f5b6860f75cf7737e89441aa9`, these workflows completed successfully on 21 December 2026:

| Workflow | Run | Result |
|---|---:|---|
| Individual Wealth Finder live acceptance | [50812124114](https://github.com/ashubagri/Varta/actions/runs/50812124114) | success |
| VARTA site checks | [50812123946](https://github.com/ashubagri/Varta/actions/runs/50812123946) | success |
| GitHub Pages deployment | [50812121084](https://github.com/ashubagri/Varta/actions/runs/50812121084) | success |
| GitLab mirror | [50812124001](https://github.com/ashubagri/Varta/actions/runs/50812124001) | success |
| Handoff workflow | [50812122275](https://github.com/ashubagri/Varta/actions/runs/50812122275) | success |
| CodeQL / push analysis | [50812121303](https://github.com/ashubagri/Varta/actions/runs/50812121303) | success |

The live acceptance job checked out the exact pushed SHA, waited for that SHA's Pages deployment, then ran the published Finder journey in Chromium. All job steps completed successfully.

## Official-source clarification — retrieved 21 December 2026

1. MCA's [IEPF services page](https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html) exposes a public “Search Unclaimed / Unpaid Amount and Shares” service alongside filing forms.
2. MCA's [IEPF FAQ](https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html) says IEPF-2 and IEPF-4 filings require investor-wise Excel attachments. This is not permission to ingest or republish those personal records.
3. MCA's [Nodal Officer search](https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html) says its result is based on latest IEPF-2 submissions, is not for legal use, and should be verified with the company.
4. MCA's [IEPF forms instruction-kit index](https://www.mca.gov.in/content/mca/global/en/help-faq/e-filing-help-kits/company-efilings/iepf-services.html) lists current kits uploaded 7 October 2025.
5. MCA Circular 07/2024 dated 17 July 2024 merged IEPF-3 into IEPF-4 and IEPF-7 into IEPF-1 for MCA V3; see [official circular](https://www.mca.gov.in/bin/dms/getdocument?mds=HUMO%252BJ649ilkfBF%252Bb%252FTxoQ%253D%253D&type=open).

**Architecture consequence:** distinguish public issuer-level search outputs and nodal-officer routing from investor-wise attachments and private investor records. Do not state that all IEPF-2 search is inaccessible: a public search route exists, while the underlying investor-wise filing attachment is sensitive. Use only public outputs permitted by the portal; never bypass login, CAPTCHA or access controls.

## Acceptance status and blockers

The repository acceptance report `data/forgotten-shareholders/INDIVIDUAL-WEALTH-FINDER-ACCEPTANCE-2026-12-20.md` documents 39/39 configured public registers loaded in its healthy-source test and synthetic privacy, matching, evidence, no-result and responsive-browser checks. This denominator means configured registers only, not all Indian issuers or investors.

This run reconfirmed exact-SHA live-browser, site, Pages and mirror workflow success. It did not independently repeat every synthetic scenario or conduct a third-party privacy audit. The acceptance report's test-source SHA is older than this run's `main`; reconcile its test inventory against current code before final acceptance.

Outstanding:
- Verify each required synthetic scenario individually against current tests and current `main`.
- Reconcile coverage denominator/freshness against actual public registers; distinguish public IEPF search from restricted investor-wise attachments.
- Validate historical issuer/successor links against primary documents and keep conflicts visible.
- Complete independent privacy/accessibility review and confirm exact-SHA live mobile/desktop behaviour.
- Nationwide exhaustive investor-search coverage is not established.

## Files changed in this run
- Added this handoff only: `data/forgotten-shareholders/handoffs/2026-12-21-2003-individual-wealth-finder-run.md`.
- No application code, datasets, prior reports or unrelated PRs changed.

## Next action
Fetch latest `main` again, inspect concurrent commits/PRs/workflows, then audit current Finder tests against the required synthetic scenario matrix. Add only Finder-specific missing tests or documentation. Keep the release gate open until all ten acceptance criteria have current exact-SHA evidence.
