# Individual Wealth Finder — 21 December 2026 05:05 IST run handoff

**Priority:** Individual Wealth Finder is the sole VARTA development priority. Do not merge, advance or start unrelated features, dossiers, issuer research, SEO/analytics or cosmetic work before final Finder acceptance.
**Canonical branch:** `main`
**Main SHA inspected before this handoff:** `e424d7820194d071ad94c8b51a1f6cb053632052`
**Repository:** https://github.com/ashubagri/Varta

## 1. Repository inspection

- Latest commit search returned `e424d7820194d071ad94c8b51a1f6cb053632052`, message: “Set Individual Wealth Finder as sole VARTA priority and refresh handoff” (21-Dec-2026 01:01 IST).
- The branch search confirms `main` exists. The master progress file was fetched from `main` before this additive handoff; its content still carries a 19-Dec snapshot and is stale relative to subsequent commits. Do not treat its old SHA or workstream priorities as current.
- Open PR inspection returned 14 open PRs. They are not part of this Finder run and remain untouched/unmerged. They include corporate-action entitlement, lead validation, dividend verification, CSE lifecycle research and dependency updates. No PR was merged or closed.
- No existing file was overwritten in this run.

## 2. Current-main workflow evidence

Fetched push-triggered workflow runs for exact SHA `e424d7820194d071ad94c8b51a1f6cb053632052`:

| Workflow | Run | Result |
|---|---:|---|
| Individual Wealth Finder live acceptance | 50669997145 | success |
| VARTA site checks | 50669997169 | success |
| GitLab repository mirror | 50669997176 | success |

These results are exact-SHA workflow evidence. They do not prove every requested synthetic case exists or that every source denominator is complete.

## 3. Current product inspection

Fetched current-main versions of:
- `individual-wealth-finder.html`
- `forgotten-shareholders.html`
- `data/forgotten-shareholders/iepf-issuer-filing-index.csv`
- the prior dated Finder acceptance handoff.

Observed implementation:
- Forgotten Shareholders links directly to the Finder and the site navigation includes the Finder.
- The Finder presents browser-tab-only clue notes, public issuer evidence search, evidence limitations, Hindi/Marwari guidance and official verification routes.
- It explicitly says personal name/family/address clues are not matched against restricted investor-wise data; only the public company clue is used for public issuer evidence discovery.
- The issuer filing index remains a workqueue: sample rows state issuer-specific original IEPF-2/IEPF-4 filing not verified/captured. The presence of a workqueue is not source integration or completed coverage.
- The page's embedded Hindi/Marwari example about Abhishek Cements/Radico Khaitan must remain a historical research illustration only, not an inference of personal ownership or entitlement.

## 4. Official-source research refreshed on 21-Dec-2026

1. MCA IEPF services directory: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html
   - Lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4, IEPF-5 and “Search Unclaimed/Unpaid Amount and Shares”.
2. MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
   - Explains IEPF-2 as the statement of unclaimed/unpaid amounts and IEPF-4 as the statement of shares transferred plus information on shares and unpaid dividend not transferred.
   - Describes mandatory investor-wise Excel attachments in company filing workflows. Do not ingest or republish those personal records.
3. MCA Data Framework PDF (document title “Data_Framework_Datasets for upload”, OCR publication dated 20-Nov-2026): https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf
   - Classifies IEPF-2 corporate entity/compliance master, IEPF-1 financial transaction/remittance details, IEPF-4 investor-wise share transaction details and IEPF-5 claims/e-verification details as Restricted Access (CAT-3).
   - IEPF-4 description explicitly includes investor names, addresses, PAN/Aadhaar/passport, folio/DP identifiers and accrued benefits. This is direct support for excluding these records from public VARTA indexes.
4. MCA IEPF-4 instruction kit (18-Jul-2024): https://www.iepf.gov.in/content/dam/iepf/pdf/iepf-forms/Instruction-Kit-Form-No-IEPF-4-20240718.pdf
   - Describes company login, webform, DSC and investor-detail Excel upload steps. It is a company filing process, not a public personal-investor bulk search feed.
5. MCA legacy investor search help: https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf
   - Describes investor-name and father/husband-name, folio and DP/client ID search combinations. Treat this as an older MCA21 help document; current portal route and field availability must be checked live before publishing step-by-step claims.
6. IEPFA official portal: https://iepfa.gov.in/login
   - Keep personal investor verification on official IEPFA/MCA/issuer/RTA routes. Never automate around CAPTCHA, login or access restrictions.

## 5. Acceptance status

**Not accepted.** The exact-SHA workflows pass, but these product criteria remain unproven or incomplete:

- A committed synthetic fixture/assertion matrix covering every requested scenario: exact and variant names; father/husband distinction; old address; joint holders; common-name collisions; former issuer and merger; physical folio; IEPF transfer; unpaid dividend; demat hand-off; missing/restricted data; false-positive candidate; deceased holder/legal heir.
- Exact coverage denominators and retrieval freshness for every public issuer-level dataset used by the Finder. “39 registers” is a configured-register count, not a nationwide issuer denominator.
- Primary evidence and conflict handling for each historical issuer/successor/security link.
- Independent privacy/false-positive validation beyond a general live-browser pass.
- Exact-main-SHA final mobile/desktop, accessibility, broken-link, no-result/error and full synthetic-scenario evidence.
- User acceptance has not been given.

Do not claim nationwide exhaustive discovery, personal ownership or entitlement. An absent public match is not evidence that no holding exists.

## 6. Files changed and next action

- This handoff is the only intended file change for this run; no application code, source data or unrelated feature was edited.
- Next Finder action: inspect and map the existing test/fixture code against the required scenario list; add only missing synthetic fixtures/assertions after fetching latest `main` again and reconciling concurrent commits. Then run full test discovery and exact-SHA Pages/live browser acceptance.
- Preserve all unrelated PRs and workstreams untouched until the Finder passes all ten acceptance criteria.
