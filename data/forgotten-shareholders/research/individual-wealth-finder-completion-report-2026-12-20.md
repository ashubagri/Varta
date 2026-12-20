# VARTA Individual Wealth Finder — release acceptance report

**Report date:** 20 December 2026  
**Feature merge:** `0bb75fb6f8b5db26901d9afce972a4fbfe2ab500`  
**Merged PR:** [#126](https://github.com/ashubagri/Varta/pull/126)  
**Release scope:** Privacy-preserving public issuer evidence discovery and official personal-search hand-off.

## Executive result

The Individual Wealth Finder is implemented, merged to `main`, deployed through GitHub Pages and passed the repository's automated acceptance suite. It is accepted as a **public-source discovery and official-verification guide**.

It is **not** an exhaustive nationwide personal-investor matching database. Restricted investor-wise MCA/IEPFA data, authenticated investor records and private demat accounts are deliberately not accessed. A missing VARTA result is never proof that no holding exists.

## Live entry points

- [Individual Wealth Finder](https://ashubagri.github.io/Varta/individual-wealth-finder.html)
- [Forgotten Shareholders](https://ashubagri.github.io/Varta/forgotten-shareholders.html)
- [Public privacy and data-handling model](https://github.com/ashubagri/Varta/blob/main/data/forgotten-shareholders/research/individual-wealth-finder-privacy-model.md)

The live Pages content fetch returned both pages successfully on 20 December 2026. The Forgotten Shareholders page links to the Finder; the Finder links to its privacy model and official MCA, IEPFA, BSE, NSE, NSDL and CDSL routes.

## Implemented

1. **Entry and guided flow:** Forgotten Shareholders navigation leads to the Finder. The responsive flow accepts optional holder name, spelling variants, father/husband relationship, former locality, company clue, non-identifying certificate description, holding category and holder status.
2. **Privacy boundary:** Personal clues remain in browser memory only. They are not used for VARTA matching, sent in fetch URLs/bodies, persisted in browser storage, or written to analytics/logs. The company clue is the only search clue used against public issuer registers. Full PAN, Aadhaar, OTP, bank credentials, signatures, complete folio/DP IDs, certificate numbers and distinctive-number ranges are not requested.
3. **Public-source integration:** 39 fixed CSV registers are loaded from the repository.
4. **Coverage disclosure:** The release snapshot contains 2,821 rows: 2,731 issuer evidence/workqueue/candidate rows plus 90 source/access/exchange/RTA metadata rows. Four metadata registers are displayed but excluded from company-name matching. Counts are mixed records, not unique issuers or verified shareholder claims. No nationwide denominator exists.
5. **Evidence and matching:** Matching is limited to issuer legal-name and alias fields. Exact/normalized/distinctive-token reasons, matched field/value, CIN/ISIN/scrip identifiers, source title, publisher/evidence class, dates, source vintage, retrieval/review date, source locator, VARTA row number, confidence/identity rationale, limitations and next verification are shown where available.
6. **False-positive controls:** Private Limited and Limited are kept distinct. Duplicate display names with different CIN/issuer IDs remain separate and produce a warning; they are not silently merged.
7. **Evidence taxonomy:** Results normalize into Verified, Partial, Unresolved, Conflicting, Restricted / inaccessible and Not checked. Unverified is never promoted to Verified. Missing status is Not checked. A no-match remains Unresolved, not proof of absence.
8. **Source resilience:** Per-register counts, latest source/review dates and Loaded/Unavailable state are shown. Partial failures preserve other results and explicitly label coverage partial.
9. **Distinct recovery paths:** Issuer-held physical folios, unpaid issuer dividends, IEPF amounts/shares, suspense accounts, historical company/security events, demat/DP checks, joint holders and deceased-holder/legal-heir routes are distinguished. Personal searches are handed off to official services.
10. **Safety:** External evidence links require HTTPS; unsafe schemes, credentials, non-standard ports and localhost are rejected. Rendered CSV values are escaped. No CAPTCHA, login or access-control bypass is used.
11. **Privacy governance:** A public threat model documents data minimisation, consent, no server-side storage, future encryption/access-control requirements, retention/deletion, audit safeguards and mandatory review before any private backend.

## Public source coverage snapshot

The 39 fixed registers cover:

- Issuer dividend and public IEPF disclosures.
- Corporate-action and company-history events.
- Legal-name/successor events and identity aliases.
- Issuer identity, security/ISIN and historical listing records.
- Delisting/lifecycle evidence, including BSE, CSE and NSE records.
- SEBI historical public notice/debarment records.
- MCA OGD company-master candidates and Lok Sabha company-status crosswalks.
- IEPF issuer/form workqueues and issuer-year annual-report/IEPF-2/IEPF-4/suspense/RTA status.
- Issuer/RTA service routes and mandate evidence.
- Regional-exchange coverage, national source coverage, official data-access classification and RTA provider directory.

**Interpretation:** The 2,821 rows are mixed public evidence, candidate identity, issuer workqueue and metadata records. They must not be described as 2,821 verified issuers, individual investors or recoverable claims. Each row's source status and limitations remain visible.

## Validation and deployment

| Check | Result |
|---|---|
| Python unittest discovery | **161 passed** |
| HTML/local-link validation | Passed |
| XML sitemap validation | Passed |
| Site-wide responsive smoke | **87 checks across 29 pages and 3 widths** |
| Finder browser/Playwright | Passed at **360, 390, 768, 1280 and 1366 px** |
| 39 public register loads | All loaded in browser test |
| Duplicate-name / distinct-CIN fixture | Passed |
| Six-state evidence taxonomy | Passed, including Unverified → Unresolved |
| Unsafe `javascript:` URL rejection | Passed |
| Partial-source failure and no-result states | Passed |
| Clear/private-clue and network privacy tests | Passed |
| Keyboard/labels/contrast checks | Passed |
| GitHub Pages deployment | Successful |
| GitLab mirror | Successful |
| Live Pages content fetch | Both Finder and Forgotten Shareholders pages returned successfully |

Workflow records:
- PR-head full acceptance suite: [50585001463](https://github.com/ashubagri/Varta/actions/runs/50585001463)
- Main site checks: [50585284717](https://github.com/ashubagri/Varta/actions/runs/50585284717)
- Main push: [50585284020](https://github.com/ashubagri/Varta/actions/runs/50585284020)
- GitHub Pages build/deployment: [50585283236](https://github.com/ashubagri/Varta/actions/runs/50585283236)
- GitLab mirror: [50585284762](https://github.com/ashubagri/Varta/actions/runs/50585284762)

**Live interaction note:** The live pages were fetched successfully, but a separate metered live-browser interaction was not started because the connected browser wallet was below zero. The repository's Playwright suite did exercise the dynamic search, source loading, failure states and five Finder viewport widths. This distinction is retained rather than claiming an unperformed live interaction.

## Acceptance matrix

| Requirement | Release status |
|---|---|
| Forgotten Shareholders entry on mobile/desktop | Implemented; live page and navigation verified, responsive tests passed |
| Optional private clues without public transmission | Implemented and tested |
| All integrated lawful public issuer registers and exact coverage | 39 registers; live per-register counts/freshness/load state; no national denominator |
| Official personal investor search hand-off | Implemented; personal records remain on official portals |
| Explainable candidate evidence/confidence/limitations | Implemented; source fields and verification states exposed |
| Historical names, successor/security/corporate-action evidence | Integrated where available; conflicts and unverified links remain labelled |
| Separate dividend, IEPF, physical, suspense and demat routes | Implemented |
| No personal-data indexing/logging/URL leakage | Static and browser privacy tests passed; no backend personal store |
| Accessibility, links, no-result/error states, CI and Pages | Automated suite and deployment passed; live content fetch succeeded |
| Main commit and cross-device handoff | Merged and documented |

## Limitations and non-claims

- No exhaustive national coverage claim is made; there is no validated national denominator.
- Investor-wise IEPF attachments and private/authenticated investor records are not searched.
- VARTA does not establish personal ownership or verified entitlement. The issuer/RTA/depository/IEPFA must confirm the exact holder and security.
- Some public records are candidate, partial, unresolved, conflicting, restricted or not checked; the UI exposes those states.
- Hindi/Marwari translation content is not yet implemented.
- No private server-side client-data feature is enabled.
- No emails, registrar contacts, claim submissions or representations were made.

## Privacy and official verification

Personal investor searches must be completed by the individual through the official MCA/IEPFA service, issuer/RTA or authorised NSDL/CDSL/Depository Participant route. VARTA is an independent research/education tool, not a government portal or claim agent. It does not guarantee recovery or claim approval.

## Repository handoff

- Feature merge SHA: `0bb75fb6f8b5db26901d9afce972a4fbfe2ab500`.
- Completion report and post-merge handoff are committed to `main` in the subsequent report commit; see repository history for its exact SHA.
- Sole development priority remains Individual Wealth Finder: source freshness, source-link validity, privacy, accessibility and user-facing verification guidance. No unrelated VARTA work should resume until the user accepts this release.


## 20 December 2026 — 12:07 IST scheduled source and repository re-verification

**Repository checkpoint observed before this update:** `main` latest commit `49b795161dda08cd264ec04360071feae2846404` (Record 20 Dec overnight VARTA handoff, PR #117). The earlier conversational checkpoint SHA `0905bf009facc60b145973601f1fb9a0837ef86d` is not the current main head and must not be used as the cross-device checkpoint. The current head at this inspection is the SHA above.

### Current official-source review (retrieved 20 December 2026)
- MCA IEPF Related Services lists IEPF-1, IEPF-1A, IEPF-2 (unclaimed/unpaid amounts), IEPF-4 (shares transferred and unclaimed/unpaid amounts not transferred), IEPF-5 (claim), the Search Unclaimed/Unpaid Amount and Shares service, and nodal-officer details: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html.
- MCA's current IEPF FAQ distinguishes the forms and describes investor-wise Excel attachments as mandatory with IEPF-2 and IEPF-4 filings. This reinforces the privacy boundary: company filing metadata may be public, but investor-wise attachments must not be assumed public or harvested: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html.
- MCA's IEPF services instruction-kit page lists the current IEPF-5, IEPF-5 EVR, IEPF-4, IEPF-1A and IEPF-1 kits, with upload date 07-Oct-2025: https://www.mca.gov.in/content/mca/global/en/help-faq/e-filing-help-kits/company-efilings/iepf-services.html.
- MCA's nodal-officer search page states that results are based on the latest IEPF-2 submitted and should be verified with the concerned company's nodal officer; it is not legal proof: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html.
- CDSL's investor corner describes the IEPF transfer and refund process and provides an ISIN search route; its shareholder corner publishes annual unpaid/unclaimed dividend and IEPF-liable-share information. These are issuer/depository guidance and issuer-level records, not a substitute for the holder's own demat statement: https://www.cdslindia.com/eservices/Investors/InvestorCorner and https://www.cdslindia.com/InvestorRels/ShareholderCorner.html.
- NSDL investor education material confirms that investors should use the IEPFA and issuer sources for unclaimed-share/dividend discovery: https://nsdl.co.in/downloadables/pdf/Presentation_on_Know_Your_Demat_Account.pdf.

### Live verification boundary
- The public web search returned current MCA/CDSL/NSDL source descriptions and the repository's latest commit/workflow metadata.
- Direct page-open requests for the two GitHub Pages URLs and several official portal URLs returned an access error in this verification channel. This is not evidence that the pages are down. No independent interactive browser session was completed in this run; automated Playwright coverage remains the prior evidence for dynamic interaction and viewport behaviour.
- Main-head push workflows associated with `49b795161dda08cd264ec04360071feae2846404` were reported successful: VARTA site checks run `50542780859`, GitLab mirror runs `50542780820` and `50542806706`. These are not a fresh Pages deployment run for the Finder release; the earlier Pages deployment evidence remains the recorded run `50585283236` from the release report and should be treated as historical evidence, not a new deployment on this head.

### Queue / priority control
- The repository search showed open PRs #121 (IEPF-5 claimant workflow note), #120 (corporate-action engine), #118 (case validation), and older unrelated evidence/maintenance PRs. They were inspected but not merged or otherwise advanced in this run. Their existence means unrelated queued work remains open; this run did not create or advance any of it.
- No unrelated VARTA feature, case dossier, research batch, automation, SEO or cosmetic change was started in this run.

### Next action
Reconcile the official IEPF search/filing guidance into the Finder's help/official-link directory only after checking the relevant existing file and current main again; then run source-link, privacy, accessibility and full acceptance tests. Obtain a separate live desktop/mobile interaction verification if the browser execution facility is available. Keep investor-wise filing attachments and personal investor records out of public GitHub. Hindi/Marwari guidance remains outstanding.


## 20 December 2026 — active Radico Khaitan acceptance scenario and latest verification

**Main checkpoint before this report update:** `c5401a108bd277bccca47e11fb7fec909fad0e07`. The completion report blob was re-fetched immediately before this update; no concurrent main change was observed.

### Live page verification
- Fresh public content fetch succeeded for both [Forgotten Shareholders](https://ashubagri.github.io/Varta/forgotten-shareholders.html) and [Individual Wealth Finder](https://ashubagri.github.io/Varta/individual-wealth-finder.html) on 20 December 2026. The landing page contains the Individual Wealth Finder entry point; the Finder contains the private-clue flow, public issuer evidence search, coverage disclosure, official investor-search hand-off and recovery classifications.
- This is a live content fetch, not an interactive browser session. A separate live interaction attempt remains blocked because the connected browser wallet balance is **-$0.424**. No payment or automatic reload was initiated.
- Current main-head GitHub Actions runs for `c5401a108bd277bccca47e11fb7fec909fad0e07`: VARTA site checks [50592102062](https://github.com/ashubagri/Varta/actions/runs/50592102062) — success; GitLab mirror [50592102078](https://github.com/ashubagri/Varta/actions/runs/50592102078) — success. The site-check job completed HTML/local-link validation, sitemap validation, mobile/tablet rendering and the Individual Wealth Finder browser privacy/failure-state test step. No new Pages deployment run was associated with this documentation-only checkpoint; prior Pages deployment evidence remains historical.

### Active real-world scenario: Radico Khaitan / historical Abhishek Cement name
- This scenario is being used only to test the Finder's public issuer discovery and official-verification hand-off. No holder name, folio, certificate number, distinctive-number range, signature, address or other personal identifier is included in this public report or test data.
- Repository search found the public Radico restructuring dossier and the synthetic Finder browser test, but did not find Radico Khaitan or Abhishek Cement Industries in the four core company-name/successor, issuer-dividend, public-IEPF and corporate-action CSV registers checked for this scenario. The public restructuring dossier is not currently itself a Finder search register.
- The Finder's existing Playwright test uses the company clue `RADICO KHAITAN` with synthetic private-clue sentinels to verify that personal fields are not transmitted. It also uses Radico as a network-failure test to confirm partial coverage. It does **not** assert a positive Radico issuer-register match or test the historical Abhishek Cement alias as a positive Finder result.
- **Scenario result:** not yet accepted. On the current integrated public-register evidence, the Finder cannot yet demonstrate a positive Radico/Abhishek company-history result from its own loaded search registers. This is a feature-coverage gap, not evidence that the holder has no shares or dividends. Holder-level ownership, merger allotment, current balance and IEPF entitlement remain official issuer/RTA/IEPFA verification questions.
- The next Finder-only implementation step is to add a primary-source-backed, issuer-level Radico / historical Abhishek Cement identity and corporate-action record to the public registers consumed by the Finder, with source citations and explicit holder-level limitations, then add a synthetic positive-match browser regression test. Do not copy any personal claim data from the private case into public files.

### Independent interaction and language blockers
- Live desktop/mobile interaction is not independently verified in this run because the metered browser wallet is below zero. The existing CI Playwright test remains successful historical/current-main automated evidence, not a substitute for the requested live interactive session.
- Hindi and Marwari user guidance are still not implemented in the live Finder.
- User acceptance is still pending; no user acceptance is claimed.

### Acceptance status after this run
- Live content and navigation fetch: **passed**.
- Main-head site checks and mirror: **passed**.
- Current public-register positive Radico/Abhishek case match: **not passed / coverage gap**.
- Independent live interaction: **blocked by wallet balance**.
- Hindi/Marwari guidance: **outstanding**.
- Fresh Pages deployment on this report checkpoint: **not verified**.
- Final acceptance: **not complete**.

### Priority control
Keep Individual Wealth Finder as the sole active VARTA development priority. Do not merge or advance unrelated open PRs, Case A/B dossier work, national issuer research, hydrogen archive, SEO/analytics, other automations or cosmetic changes. The Radico scenario may be used only as a privacy-safe acceptance test for the Finder; do not expand the separate case dossier in this workstream.
