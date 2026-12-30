# Individual Wealth Finder — consolidated acceptance evidence register

**Register date:** 27 December 2026 (IST)  
**Repository:** `ashubagri/Varta`  
**Original baseline main SHA:** `bd012745047c529006a6ddcc92ec378c5cb03a49`  
**Latest verified main SHA (30-Dec-2026):** `b986a004fa5dd1e59a35fc9f57e0b2b369aaa74f`  
**Status:** Working evidence ledger; **not an acceptance declaration**.  
**Companion CSV:** `individual-wealth-finder-consolidated-acceptance-evidence-register-2026-12-27.csv`

## Purpose

This ledger is the single work-control index for the six remaining Finder acceptance areas. Each CSV row represents one discrete register/source, test, conflict, independent review or indexing action. It points to prior evidence, records what that evidence actually proves, and specifies the next action. Update the existing row when the same item is rechecked; create a new row only for a genuinely new source/test/conflict. Never create a duplicate work item simply because it appears in another PR or report.

## Snapshot and evidence anchors

- Current main: `bd012745047c529006a6ddcc92ec378c5cb03a49` (verified 27-Dec-2026).
- PR #168 — [39-register snapshot/provenance audit](https://github.com/ashubagri/Varta/pull/168), head `36b55584b6c602d1760d4a733d38078f2056560f`, based on current main. Structural result: 39/39 files fetched and parsed; 2,859 mixed-grain rows; zero exact duplicate full rows within each file; 2,065 row observations have syntactically valid HTTP(S) URL fields; 12 malformed URL-field cells across two registers. URL presence is not live-source validation.
- PR #161 — [issuer evidence verification batches](https://github.com/ashubagri/Varta/pull/161), head `a1f5279611a54f58ddea57a78d898a7d71395436`, based on older main `b87ffb76c5bc8c4f2848a637bf6fbb1029d0b499`; 136/136 existing issuer-verification rows reviewed, but security-history, successor/name events, IEPF filings, RTA evidence and annual-report coverage remain. Branch/base divergence must be reconciled before integration.
- PR #167 — [Finder evidence navigator](https://github.com/ashubagri/Varta/pull/167), head `02a3b23299a230828fbfe1e74e91187d7368737c`, based on current main; exact-head workflow `51930711716` passed its stated CI/browser suite. It is Draft and not deployed.
- Prior [21-Dec acceptance report](https://github.com/ashubagri/Varta/blob/main/data/forgotten-shareholders/research/individual-wealth-finder-final-acceptance-report-2026-12-21.md) records deployment/live browser PASS for older SHA `0589518f4685e08daa7021934f2deff49482014a`, but expressly withholds full acceptance because provenance, lineage and independent review are incomplete. Those results do not automatically pass current main.

## How to use the register

- **PASS** means the exact scoped test was run on the exact stated SHA and evidence is linked.
- **PARTIAL** means some structural or bounded checks passed but the whole criterion is not met.
- **OPEN** means work is required; no completion claim.
- **BLOCKED** means a specific dependency currently prevents execution.
- **NOT STARTED** means no qualifying evidence of the requested work.
- **CONFLICT** identifies an unresolved identity/security question with no safe canonical mapping.
- **QUARANTINED** means a conflict has an explicit fail-closed disposition: observations remain separate and cannot participate in canonical identity/security joins until specified primary evidence is obtained. Quarantine is not proof of absence or legal resolution.
- **CORRECTED** means the scoped integrity question is resolved by traceable evidence; separate legal/security continuity questions may remain open.
- Freshness and provenance are separate columns. A retrieval date alone does not prove a source is authoritative; a URL alone does not prove that it resolves or supports a row.
- Keep historical event date, source publication date, source data cutoff, retrieval date and VARTA review date distinct.
- Preserve source errors as access outcomes; a browser-reader internal error is not a dead-link finding.
- Do not infer legal identity, successor security, ownership, entitlement, current listing status or investor holdings from name similarity, a candidate CIN/ISIN, a notice cohort or an index entry.
- Do not add personal investor clues or restricted records to this public register.

## Known high-priority work queues

1. Annual-report coverage: 352 rows; prior audited state 331 unchecked, 5 access-restricted, 16 reviewed; 336 rows lacked a document URL in the prior audit. Recount on the chosen exact baseline before starting a new batch.
2. Issuer/RTA routing: 71 mixed contact/mandate rows; only 3 URL-bearing; 68 historical-name routes still need current issuer-specific RTA confirmation. Provider directories are not issuer mandates.
3. IEPF filing evidence: 164 form-status rows across 82 VFS IDs; original issuer-specific IEPF-2/IEPF-4 filing receipts remain unverified.
4. Historical listing/security: eight malformed URL-field cells in `historical-listing-evidence.csv`; preserve rather than auto-remap. CSE 217-company notice has only bounded visual inspection to date.
5. OGD company-master candidate sources: sandbox/demo endpoint is not reliable current company evidence; underlying dataset cutoff remains 2023-11-03 despite later catalogue update.
6. Conflicts listed individually in the CSV include ACC former-name discrepancy, Frontline scrip mismatch, CIN-prefix conflict, CSE listing date/status discrepancy, Hi-Tech/Gujarat Winding legal history, Suven/Cohance certified ROC gap, Naisargik ISIN, Interactive Financial security lifecycle, Infosys historic ISIN chain, SecUR/Suumaya chronology, Ganesh Foundry BSE orders and VFS-0105 ID integrity.

## Acceptance rule

The Finder remains **not fully accepted** until the exact current accepted main SHA has a verified Pages deployment and live desktop/mobile test; all 39 registers have row-level source freshness/provenance dispositions; historical issuer/successor-security conflicts are resolved or explicitly quarantined with a justified disposition; independent privacy, false-positive and accessibility reviews are documented; and a final report is published. Google indexing requests are tracked separately and may be made only after live eligibility checks; a submitted request is not proof of indexing.

No merge, deployment, main write or production change is authorised by this register. Existing Draft PRs remain separate workstreams until their base/head divergence and evidence are reconciled.

## Reconciled prior-session security research (27-Dec update)

A retrospective audit note now preserves Runs 9–11, researched on 26-Dec but not committed because the issuer-verification branch had diverged from main: [security-history retrospective Runs 9–11](register-audits/security-history-retrospective-runs-09-11-2026-12-27.md). The companion CSV adds 27 retrospective rows for SEC-0021–SEC-0027, SEC-0038–SEC-0047 and SEC-0048–SEC-0057, plus correction item REC-01 and 20 fresh source recheck rows SRC-11–SRC-30. Nineteen security-history assessment rows now carry 27-Dec source-retrieval observations. These are retrospective summaries, explicitly not freshly rechecked in this turn; no claim is promoted to VERIFIED.

**Correction:** SEC-0065–SEC-0069 were already present in the 26-Dec main snapshot. The prior-session record does not establish that they were newly researched yesterday. The earlier assistant attribution was unsupported and is corrected in REC-01.

The register now contains 127 unique item IDs (79 original + 27 security-history assessments + 1 correction + 20 fresh source rechecks). The 39-register provenance status remains PARTIAL: targeted source rechecks do not substitute for full row-level source retrieval across all 39 registers.

## Live page and Google Search Console recheck — 27-Dec-2026

- Static fetch of `individual-wealth-finder.html` and `forgotten-shareholders.html` returned page content; both declared canonicals match the requested URLs, robots directive is `index,follow`, and the Finder includes a responsive viewport declaration. This is not an interactive browser test and does not independently prove which SHA GitHub Pages deployed.
- Google Search Console URL Inspection through the connected property reports:
  - Individual Wealth Finder: **Submitted and indexed**, successful fetch, Google canonical matches user canonical; last crawl 22-Dec-2026.
  - Forgotten Shareholders hub: **Submitted and indexed**, successful fetch, Google canonical matches user canonical; last crawl 18-Dec-2026.
  - Five English guides — `forgotten-shareholder-search-guide.html`, `forgotten-shares-inherited-family.html`, `old-physical-share-certificates.html`, `company-name-change-merger-old-shares.html`, `unclaimed-dividend-iepf-search.html` — each report **URL is unknown to Google**.
- The Search Console connector available here is read-only for URL Inspection; it has no request-indexing action. TinyFish wallet remains `-$0.424`, so the dynamic browser request path cannot start. **No new indexing request was submitted.**
- These findings are recorded in CSV item SRC-29 and update IDX-01/IDX-03. The live desktop/mobile interactive acceptance test remains open.


## Exact-main Pages deployment gate — verified

GitHub Actions Pages build/deployment run **51927798790** completed successfully on exact main SHA `bd012745047c529006a6ddcc92ec378c5cb03a49` on 26-Dec-2026. On 27-Dec, static live fetches of the Finder and Forgotten Shareholders hub returned content; the requested URLs match declared canonical URLs, robots is `index,follow`, and responsive viewport metadata is present. **TST-01 is now PASS** for exact-main deployment and static live reachability. It does not pass TST-02/TST-03: interactive desktop/mobile browser acceptance remains open.

## CI browser regression and independent-review packet — 27-Dec-2026

GitHub Actions [run 52055392499](https://github.com/ashubagri/Varta/actions/runs/52055392499) completed SUCCESS on PR #169 head `e33452575744e88c27c2de5c81cb5f9d6330e5e0`. The workflow passed HTML/local-link checks, sitemap validation, browser dependency installation, mobile/tablet checks and the Finder privacy/failure-state Playwright test.

The Playwright script starts a **local HTTP server** from the checked-out repository. It is not a live GitHub Pages browser session. It tests 360/390/768/1280/1366px, 14 synthetic scenarios, personal clue non-leakage into URL/request body/localStorage/sessionStorage, no-result/partial-source failure/clear states, labels, skip link, landmarks, focus, live regions and contrast. The Python unit-test step is configured `continue-on-error` due known baseline failures; the workflow's overall success is not a clean unit-suite pass.

TST-02 and TST-03 are PARTIAL for local PR-checkout browser testing; live published desktop/mobile interaction remains outstanding. TST-06 is PASS for automated local CI regression only.

A reviewer packet is prepared at `data/forgotten-shareholders/research/independent-review-handoff-2026-12-27.md`. It defines separate privacy, false-positive and accessibility scopes, synthetic-only data rules, evidence requirements, reviewer independence declarations, sign-off template and fail-closed acceptance rules. No independent review is claimed to have occurred.


## 30-Dec-2026 release-candidate verification update

**Current main SHA:** `b986a004fa5dd1e59a35fc9f57e0b2b369aaa74f`.

- **TST-01 PASS:** live acceptance workflow `52682690286` waited for the Pages deployment of this exact main SHA before testing.
- **TST-02 PASS:** published Finder desktop journey passed at 1366×900, including hub-to-Finder navigation, page structure, official hand-off links, Hindi/Marwari guidance, synthetic lookup, privacy checks and Clear/reset.
- **TST-03 PASS:** published Finder mobile journey passed at 390×844 with no horizontal overflow.
- The same live run exercised the Blue Diamond / Bhuvan Tripura false-positive regression and confirmed the two issuer result sets did not cross-attach.
- **TST-04 PARTIAL:** PR #170 exact-head run `52683088038` passed both workflow jobs. Its strict validator covered all 39 configured CSVs and 2,859 mixed-grain rows. The branch remains unmerged, so the result is not yet a final-main result.
- PR #170 head: `76f5c032d3c3d27f64ebe0ba92c1dc3bc2271497`; PR #169 ledger update head: `549c21af96968366f2b063a1de2d040a78a9e9d8`. Both remain Draft and unmerged, and both need base reconciliation and human diff review.
- **CTL-01 BLOCKED:** GitHub's branch endpoint currently reports `main.protected=false`; the repository rulesets collection is empty. Protected main is not configured. The owner/admin must enable and verify the required branch rules before candidate integration.
- **Source-evidence gate remains PARTIAL:** all 39 register-level provenance rows remain PARTIAL. Structural parsing, URL syntax and browser success do not establish row-by-row primary-source authority, freshness, or claim support. The annual-report, issuer/RTA and IEPF filing evidence queues remain open.
- **Independent reviews remain NOT STARTED:** no signed independent privacy, false-positive or accessibility review has been produced.

**Release decision:** NOT ACCEPTED. The current-main live browser gate has passed, but protected main, final-main structural validation, row-level provenance completion, independent sign-offs and the final exact-SHA acceptance report remain mandatory. Re-run current-main live tests after any later production commit.


## 30-Dec-2026 — branch reconciliation, source triage and reviewer blockers

### Candidate branch reconciliation
- PR #169 branch was reconciled with current main `b986a004fa5dd1e59a35fc9f57e0b2b369aaa74f` as a second parent; merge commit `b9bdab44e8ec7380253a59ca3e0b25b46ed2dc0c`. Subsequent ledger/source-triage commits are on this reconciled branch.
- PR #170 branch was reconciled with the same main SHA as a second parent; merge commit `c5e7846720c25372420ee7c0b9c4a164597c5cef`.
- Both candidate trees were retained. Main's current tree SHA equals the original baseline tree SHA, so the two main-only commits introduced no net tree changes to be merged into the candidate branches.
- Exact-head CI was triggered for both reconciled candidates. PR #170's structural validator passed on run `52684407838`; its HTML/mobile/privacy job was still running at the latest check. PR #169's site-check run `52684401667` was still running at the latest check. Do not mark either full run passed until all jobs complete.

### Annual-report source backlog — bounded cohort triage
- Added `SRC-31` for VFS-0023, Girish Hotels Resorts and Health Farm Ltd., covering five FY rows (FY2021-22 to FY2025-26).
- Added `SRC-32` for VFS-0068, Welcome Coir Industries Ltd., covering five FY rows (FY2021-22 to FY2025-26).
- Official MCA records found: Girish Hotels' registration/CIN in the MCA 1991 registration list; Welcome Coir's name/CIN in an MCA director-defaulter list. Neither document proves current status or the target annual-report filing status.
- Secondary sources report old filing dates for Girish Hotels and strike-off/old filing status for Welcome Coir; Welcome Coir also has inconsistent historical BSE code/ISIN versus "not currently traded" secondary data. These are explicitly treated as leads only.
- Updated ten issuer-year research notes and the companion audit file `register-audits/annual-report-source-triage-girish-welcome-coir-2026-12-30.md`. Annual-report status remains `Not yet checked`; no document URL or filing date was invented; no row was counted as completed. The 331-row unchecked annual-report backlog is not reduced by these triage records.

### Independent reviews and repository protection
- Created issue [#171 — obtain three independent Finder sign-offs](https://github.com/ashubagri/Varta/issues/171), covering privacy/data handling, false-positive/identity resolution, and accessibility. These reviews remain NOT STARTED until independent human reviewers submit dated, SHA-specific evidence and findings. Implementer self-review and AI-generated reports do not count.
- Created issue [#172 — protect main](https://github.com/ashubagri/Varta/issues/172). Latest check confirms `main.protected=false`, protection disabled, required status-check enforcement off, and no repository rulesets. Owner/admin action is required.
- PR #169 and PR #170 remain Draft and unmerged. Keep them that way until protected main, independent diff review and exact-head checks are satisfied.

**Release status remains NOT ACCEPTED.** Live published Finder desktop/mobile acceptance is PASS on main SHA `b986a004fa5dd1e59a35fc9f57e0b2b369aaa74f`; full 39-register source provenance and independent reviews remain incomplete.


### Additional primary-source recheck — Jullundur Motor Agency FY2025-26
- Added `SRC-33` after reopening the exact 136-page NSE-hosted annual-report PDF.
- The NSE filing letter (printed p.1) identifies JMA scrip `JMA` and CIN `L35999HR1998PLC033943`.
- Board Report (printed p.19) states that FY2017-18 final dividend and FY2018-19 interim dividend with corresponding shares were transferred to IEPF during FY2025-26; it lists unclaimed dividends for FY2019-20 through FY2024-25.
- Corporate Governance (printed p.52) reports 2 holders and 1,510 shares transferred into and outstanding in the unclaimed suspense account at 31-Mar-2026. MAS Services Limited and the IEPF nodal officer are identified in the shareholder-information section.
- This confirms the issuer's disclosure, not the underlying IEPF-2/IEPF-4 filing receipts or any individual's entitlement. The annual-report review row already existed; this recheck does not reduce the 331-row unchecked annual-report queue.


## 30-Dec-2026 — Aditya Alkaloids primary-source recheck

- Added `SRC-34` and a bounded audit for VFS-0002 covering FY2021-22 to FY2025-26.
- Official SEBI director-debarment and Southern East Region vanishing-company records corroborate the historical ADITYA ALKALOIDS LTD name and Hyderabad/incorporation context; the 25-Jul-2003 Lok Sabha answer includes it among 161 companies against which prosecutions had been launched.
- This does not establish conviction, current legal status, annual-report filing, operative BSE delisting, BSE code/ISIN lifecycle or continuity with a similarly named private-company candidate. No annual-report PDF was retrieved; all five FY statuses remain `Not yet checked`.
- No current CIN, security, successor or RTA mapping was promoted. The annual-report unchecked count is not reduced by this source triage.


## 30-Dec-2026 — Alps Motor Finance BSE status chronology

- Added `SRC-35` for VFS-0004 and updated the issuer-verification record plus five issuer-year coverage research notes.
- BSE's official 24-Aug-2015 press release states BSE scrip 538423 was suspended from trading effective 26-Aug-2015. IDBI Capital's delisted-shares page reproduces the BSE trading-member notice dated 22-Aug-2024 identifying Alps Motor Finance Limited, scrip 538423, with compulsory delisting effective 26-Aug-2024 after suspension exceeding six months.
- The original BSE notice/order and public exit/valuation notice are still required. Secondary profiles show ISIN `INE729P01022`, but no depository/BSE primary ISIN lifecycle record was retrieved; do not promote it to verified.
- Current MCA legal status, dissemination-board status, RTA mandate, annual-report filing evidence and holder entitlement remain open. The five annual-report statuses were not changed.


## 30-Dec-2026 — Advance Bio-Coal primary regulatory recheck

- Added `SRC-36` and a bounded audit for VFS-0003. The issuer-verification narrative now includes SEBI's official enforcement archive entry for an unserved show-cause notice dated 07-Jan-2014 in the matter of Advance Bio Coal (India) Limited, published 24-Dec-2019.
- The official SEBI 1999 notice and Lok Sabha 2000 answer corroborate historical issuer name/regulatory context. The SCN landing page does not expose the notice text or outcome.
- Candidate CIN `L10102GJ1994PLC023901` and BSE scrip `531271` remain secondary leads. No current status, conviction, BSE delisting date, ISIN, successor or RTA mapping was promoted.
- No annual-report PDF was reviewed; FY2021-22 to FY2025-26 remain `Not yet checked`.
