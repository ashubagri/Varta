# Individual Wealth Finder — exact-main checkpoint (12:07 IST)

Repository: https://github.com/ashubagri/Varta  
Main SHA before this handoff: `23f062a2deed5baeef0a64a36acc81a52d119061`

## Work in this batch
- Re-fetched main, recent commits, open PRs, exact-SHA workflows, Finder scenario fixtures, browser test, all-39 structural ledger, provenance ledger, final acceptance report and independent-review checklist.
- Confirmed the prior batch changed `data/forgotten-shareholders/nse-delisting-committee-orders-2016-2018.csv` only: 18 cohort rows now cite NSE Circular CML37794 and preserve the distinction between exchange-level effective delisting and missing individual committee-order/holder-payment evidence.
- No unrelated VARTA work was advanced in this batch.

## Exact-SHA workflow state
- Main SHA checked: `23f062a2deed5baeef0a64a36acc81a52d119061`.
- Finder live acceptance run [51266850349](https://github.com/ashubagri/Varta/actions/runs/51266850349): **success** on this exact SHA.
- Pages build/deployment run [51266848150](https://github.com/ashubagri/Varta/actions/runs/51266848150): **success** on this exact SHA.
- GitLab mirror run [51266850315](https://github.com/ashubagri/Varta/actions/runs/51266850315): **success** on this exact SHA.
- Site checks run [51266850386](https://github.com/ashubagri/Varta/actions/runs/51266850386): **queued** at check time; no pass claimed.
- The browser test file drives all 14 synthetic scenarios through the guided UI and checks local-only personal clues, company-only public search, no-result behavior, storage/URL/request leakage, labels and responsive widths. The exact-SHA live acceptance workflow passed; site-check workflow remains pending.
- An older live acceptance run for parent SHA `69ee337e9fe32c9618a4449d390f64ae487de073` failed and its deployment/mirror runs were cancelled during rapid sequential commits. It is not treated as evidence against the later exact-SHA successful run.

## Data/provenance state
- The configured Finder source list has 39 files. The structural audit ledger currently has 39 rows, but its own contents show only a subset have individual provenance audits; it is not truthful to say all 39 are fully audited.
- The provenance ledger currently contains 24 unique entries and leaves 15 structural files without an individual provenance entry (per latest audited handoff snapshot). Counts must be re-derived from current main before the next audit batch.
- `delisting-evidence-register.csv`: 155 event rows; 144 lack VFS issuer mapping. No speculative name-only mappings were added.
- Identity/security conflicts remain explicitly unresolved where primary evidence is insufficient, including Suven/Cohance CIN transfer history, ACC predecessor-name history and selected historical security continuity.
- Product scope remains public issuer-evidence discovery and official personal-verification guidance, not nationwide personal-investor search.

## Hard blockers
1. Full 39-file individual audit with verified counts, source lineage, vintage/retrieval, missingness and coverage boundaries.
2. Primary-source identity and successor-security lineage conflicts not fully closed.
3. Full exact-main site checks still pending for this SHA.
4. Independent human review issue [#128](https://github.com/ashubagri/Varta/issues/128) remains open, unassigned, and has no independent written report/sign-off. Checklist: `data/forgotten-shareholders/research/independent-reviewer-checklist.md`.
5. User acceptance of final evidence report not yet recorded.

## Next action
- Re-check the queued exact-SHA site-check run; inspect any failure logs and repair only demonstrated defects.
- Continue the next individual provenance audit from the 39-file ledger, selecting a configured source file with no individual provenance record. Re-fetch main and the target file immediately before editing.
- Keep the external reviewer gate open; do not self-certify or declare final acceptance.


## Post-commit provenance ledger reconciliation

After this handoff was committed, the current main provenance and structural CSVs were parsed directly with a quote-aware CSV reader. Both contain 39 data rows; the provenance ledger contains 39 unique register_file values and every structural row has a corresponding provenance entry. This supersedes the older 24-entry / 15-missing-entry statement in the preceding handoff body. The structural status distribution still has 10 rows marked `OPEN — structural count only`; therefore 39/39 files have provenance ledger entries, but not all 39 have a completed source-level freshness, missingness and coverage audit. The remaining 29 rows have individually recorded audit outcomes, several of which explicitly retain source access, primary evidence, or lineage gaps. The 39-file denominator also includes metadata and research-queue files, not 39 verified issuer registers. No claim of complete 39-register acceptance is made.


## 23-Dec-2026 13:08 IST — site-check regression repair

- Main at start of batch: `e375f52110f1d25e5e6cbb5d2bb76a2c80afbb0c`; implementation commits: `2cafbbf7512a373de62c44468413ffc80c76c684` and `1e336291d924d50633cfb354d4731919524d02ff`.
- Re-fetched affected test files and main immediately before editing. No application or source-register data was changed.
- Diagnosed exact-SHA site-check failure run 51267719562. The 177-test suite had 1 NameError and 2 stale assertions: missing local `read_rows` helper in `tools/test_individual_wealth_finder.py`; NSE circular test expected old wording after the source note was strengthened; parliamentary crosswalk test assumed every row used the same limitations phrase despite explicit row-level caveats.
- Restored the CSV helper and aligned the evidence tests with the current primary-source limitations. This changes test correctness only; it does not upgrade any issuer evidence or close lineage gaps.
- Exact main SHA after these edits must be re-fetched before any further change. New site-check, Pages and live-browser workflows are required for that SHA; do not infer results from earlier runs.
- Independent reviewer issue #128 remains open/unassigned with no independent sign-off. No other VARTA work was advanced.
- Next: inspect the new exact-SHA site-check result and its logs; repair any remaining demonstrated test failures. Then continue one unresolved source-level register audit and record only primary evidence. Keep release gate open.


## 23-Dec-2026 14:09 IST — evidence-test regression repair

- Main before this batch: `b3ffc15ad15fb51a1becedb92d0d9e2b0fbf29c0`.
- Exact-SHA site checks run [51278164971](https://github.com/ashubagri/Varta/actions/runs/51278164971) failed after the prior repair. The 177-test run had three failures, all in stale assertions rather than product code:
  1. NSE order-index rows use two valid limitation phrasings: circular rows say they are not the individual committee order; index-only rows say the linked order PDF was not extracted.
  2. Parliamentary crosswalk rows use different historical evidence limitations; some state only that the historical filing position is not a current compliance finding.
  3. Multiple source rows can exist for one VARTA issuer ID; the test incorrectly required every duplicate identity/verification row to repeat the SEBI notice URL instead of checking that the notice-backed row exists.
- Re-fetched both affected test files and the source CSVs on main before editing. Changed only:
  - `tools/test_forgotten_shareholders_evidence.py`
  - `tools/test_individual_wealth_finder.py`
- Commits: `5e92e00bbc5aaf819285a050522f2d3a3fa5ab2d` (row-level source-limit assertions) and `6c561c2689bb1b9fd32fe464621288f7f8019edf` (notice provenance assertions across duplicate evidence rows).
- No production UI, personal-data, issuer-source or lineage data changed. These edits do not resolve any issuer identity conflict.
- At check time, run [51288998492](https://github.com/ashubagri/Varta/actions/runs/51288998492) (site checks) and run [51288998685](https://github.com/ashubagri/Varta/actions/runs/51288998685) (Finder live acceptance) were in progress for the earlier test-fix commit `5e92e00...`; the latest test commit `6c561c2...` had no push run returned yet. No green result is claimed for the latest main SHA.
- The handoff commit itself will create another SHA; re-fetch main and require exact-SHA site checks, Pages deployment and Finder live acceptance for that final SHA.
- Remaining hard gates unchanged: 39-file audit still has 10 source-level OPEN entries; issuer/security lineage conflicts remain; external independent reviewer issue #128 has no written sign-off; final user acceptance not recorded.
- Next: inspect the in-progress 5e92e00 workflow logs/results, then verify fresh exact-main workflows after this handoff. Continue the next open source-level audit only after the test suite is green.


## 23-Dec-2026 14:10 IST — second exact-SHA test diagnosis

- Site-check run [51289018797](https://github.com/ashubagri/Varta/actions/runs/51289018797) for `6c561c2689bb1b9fd32fe464621288f7f8019edf` still failed 177 tests with three assertion mismatches. Logs showed:
  1. The 2020 NSE file contains an extracted individual committee order for BS Limited, unlike the 2016–18 index/circular-only cohort.
  2. A parliamentary limitation says “does not prove exchange/security identity” rather than the other previously enumerated wording.
  3. A notice-only row explicitly says “no legal identity or security continuity inferred” instead of using the literal word “unresolved”.
- Re-fetched the current test files before the next edits. Updated only the assertions to distinguish primary individual orders from index-only rows and to accept the dataset's explicit non-inference language. No production data or application code changed.
- New commits: `d193fdc69535b8e98bcd295ad753e54f2c7df824` and `19ebc72b4ba788ffd80a8fc6fba381ed1bd25d04`.
- The exact-SHA run for `19ebc72...` was not yet returned by GitHub at handoff time. No green site-check result is claimed. Finder live acceptance on the earlier SHA passed, but it does not substitute for latest-main verification.
- Next: inspect the new site-check run and fix only any further demonstrated failures. After handoff commit, re-fetch the final main SHA and exact-SHA site checks, Pages deployment and Finder live acceptance.
- Hard release gates remain open: 10 register files have source-level OPEN status; identity/security conflicts remain; independent reviewer issue #128 has no written human sign-off; user acceptance is not recorded.


## 23-Dec-2026 15:02 IST — third exact-main site-check repair

- Main before implementation: `e8a6f8f40b758e95258658871c0013377eaf2bb4`.
- Exact-SHA site-check run [51289139730](https://github.com/ashubagri/Varta/actions/runs/51289139730) failed in the 177-test suite with two stale evidence assertions. Finder live acceptance [51289139562](https://github.com/ashubagri/Varta/actions/runs/51289139562) passed on `8035d69f13cb48185ec0f3530b9a7c752d68efbc`; GitLab mirror [51289139686](https://github.com/ashubagri/Varta/actions/runs/51289139686) succeeded.
- Failure evidence: Surana Industries' individual NSE order note states “delisting effective 02-Mar-2020” rather than the literal phrase “effective date”; one parliamentary crosswalk row states punctuation differs and asks for legal-identity verification rather than repeating the historical ROC limitation.
- Re-fetched `tools/test_forgotten_shareholders_evidence.py` and main immediately before editing. Changed only that test file: accept either effective-date wording while requiring an operative-date statement; allow the punctuation-variant limitation only when it explicitly requires legal-identity verification. No product code or issuer data changed.
- Implementation commit: `e8a6f8f40b758e95258658871c0013377eaf2bb4`. At handoff check, GitHub had not yet returned push workflow runs for this SHA; no pass is claimed.
- Remaining hard gates: ten structural entries still marked source-level OPEN; Suven/Cohance, ACC and selected ISIN/security lineage conflicts remain; independent human review issue #128 is open with no signed report; final user acceptance is absent.
- Next: verify site checks, Pages and live Finder acceptance for the exact latest main SHA. Diagnose only demonstrated failures. Then continue one open register source audit; keep external reviewer gate open.


## 23-Dec-2026 15:43 IST — third exact-main site-check repair result

- Current parent main before this repair: `c1f12ee590db10496c32ee414b9381ed410e0aa5`.
- Exact-SHA site-check run [51298777825](https://github.com/ashubagri/Varta/actions/runs/51298777825) failed in the 177-test suite with two stale evidence assertions. The other parent-SHA checks passed: Finder live acceptance [51298777823](https://github.com/ashubagri/Varta/actions/runs/51298777823), GitLab mirror [51298777885](https://github.com/ashubagri/Varta/actions/runs/51298777885), and CodeQL [51298778300](https://github.com/ashubagri/Varta/actions/runs/51298778300).
- Failure 1: Entegra's NSE public notice explicitly says the individual committee order was not yet retrieved; the test accepted only two older formulations. Failure 2: the parliamentary crosswalk explicitly says to verify legal identity before merge; the test's accepted limitation vocabulary omitted that exact safeguard.
- Re-fetched current main and `tools/test_forgotten_shareholders_evidence.py` before editing. Changed only the test assertions to accept those exact evidence limitations; no application code, issuer data or public product claims changed.
- Test repair commit: `9c11b59b018acbb06fb7afb25b5d53a6f2e866f0`.
- Exact-SHA runs queued for the repaired SHA at handoff time: site checks [51306903255](https://github.com/ashubagri/Varta/actions/runs/51306903255), Finder live acceptance [51306903035](https://github.com/ashubagri/Varta/actions/runs/51306903035), GitLab mirror [51306903086](https://github.com/ashubagri/Varta/actions/runs/51306903086), Pages deployment [51306900046](https://github.com/ashubagri/Varta/actions/runs/51306900046). No pass is claimed until these finish.
- Remaining release gates: register provenance and primary-source lineage gaps; full final synthetic/privacy/accessibility evidence; independent external reviewer issue #128 (reviewer not yet nominated); and explicit user acceptance.
- Next: inspect the queued exact-SHA runs and repair only demonstrated failures. Continue the next individual register audit after test suite is green; keep the independent-review gate open until a real reviewer publishes signed findings.


## 23-Dec-2026 15:43 IST — evidence assertion repair and SEBI register audit

- Re-verified current main and exact-SHA workflows. Main before this batch: `c1f12ee590db10496c32ee414b9381ed410e0aa5`.
- Site-check run [51298777825](https://github.com/ashubagri/Varta/actions/runs/51298777825) failed 177 tests with two stale assertions; Finder live acceptance [51298777823](https://github.com/ashubagri/Varta/actions/runs/51298777823), GitLab mirror [51298777885](https://github.com/ashubagri/Varta/actions/runs/51298777885) and CodeQL [51298778300](https://github.com/ashubagri/Varta/actions/runs/51298778300) passed.
- Repaired the two assertions in `tools/test_forgotten_shareholders_evidence.py` (commit `9c11b59b018acbb06fb7afb25b5d53a6f2e866f0`). Exact-SHA site checks then found one further explicit unresolved legal-name limitation in the Caldyn A/Caldyn Aircon crosswalk; live acceptance aborted because the exact-SHA Pages deploy job was cancelled before browser testing. The test log shows 177 tests with one remaining failure; the Pages job conclusion was `cancelled`, not a browser assertion failure.
- Re-fetched current main and test file before the next change. Updated only the crosswalk assertion to accept the source's exact wording “preserve as unresolved until primary legal name history is obtained,” while asserting the primary-legal-name-history qualifier. Repair commit: `d61c94f5c3214c75bb72b320a7325800cc380cf6`.
- Separately completed the 70-row `sebi-vanishing-notice-1999.csv` audit against the official SEBI HTML notice dated 1999-09-14 (direct page checked 2026-12-23). Updated the source-provenance and structural-audit rows. It is a historical show-cause/public-notice name cohort only; CIN, current status, listing and legal-entity uniqueness remain unverified. No director addresses or personal details were copied.
- Current structural audit re-count: 39 configured files; 9 remain `OPEN`; 14 are `INDIVIDUAL AUDIT RECORDED`; 15 are `INDIVIDUAL DATA-QUALITY AUDIT RECORDED`; 1 is metadata-only `AUDITED`. These statuses do not mean all 39 are fully primary-verified.
- Latest main before this handoff: `d61c94f5c3214c75bb72b320a7325800cc380cf6`. Exact-SHA site checks [51307182831](https://github.com/ashubagri/Varta/actions/runs/51307182831), Finder live acceptance [51307182792](https://github.com/ashubagri/Varta/actions/runs/51307182792), GitLab mirror [51307183086](https://github.com/ashubagri/Varta/actions/runs/51307183086) were queued; Pages deployment [51307180397](https://github.com/ashubagri/Varta/actions/runs/51307180397) was pending. No green result claimed.
- Independent review remains an external dependency. Issue #128 now explicitly asks the project owner to nominate an independent reviewer or arrange one; no reviewer is assigned and no signed report exists.
- Next: inspect exact-SHA workflows for this handoff and fix only evidenced failures; continue the remaining 9 OPEN register audits and issuer/security lineage work. Do not claim acceptance or disable hourly automation.


## 23-Dec-2026 16:01 IST — latest exact-main test repair

- Re-fetched main at `e67639b872e6056f1cb3e61da1d176f535bb649e` and the affected test file before editing.
- Exact-SHA site-check run [51307241856](https://github.com/ashubagri/Varta/actions/runs/51307241856) failed in the 177-test suite with one assertion omission: the ESSKAY TELECOM parliamentary crosswalk row says “Historical ROC statement only; legal suffix/CIN not supplied.” The test's accepted limitation phrases omitted this explicit caveat.
- Changed only `tools/test_forgotten_shareholders_evidence.py` to accept that exact legal-suffix/CIN limitation. No issuer mapping, source data, product code or personal data changed.
- Test repair commit: `e67639b872e6056f1cb3e61da1d176f535bb649e`. New exact-SHA site checks, Pages deployment and Finder live acceptance are required; results are not yet available at handoff time.
- Latest prior SHA `ff6e726828c690add299e1a88988cae877e31fa1`: Finder live acceptance [51307242094](https://github.com/ashubagri/Varta/actions/runs/51307242094) and GitLab mirror [51307241814](https://github.com/ashubagri/Varta/actions/runs/51307241814) passed; site checks [51307241856](https://github.com/ashubagri/Varta/actions/runs/51307241856) failed as described. Exact-SHA Pages deployment was cancelled [51307180397](https://github.com/ashubagri/Varta/actions/runs/51307180397).
- Open release gates remain: register source-level audits, primary issuer/security lineage conflicts, independent human review (issue #128; no reviewer/sign-off), full final privacy/accessibility evidence, and explicit user acceptance.
- Next: inspect exact-SHA site checks and live acceptance for this repair; then continue an unresolved register audit only after tests pass. Do not claim acceptance or disable the recurring task.


## 23-Dec-2026 17:02 IST — spacing-variant crosswalk test repair

- Re-fetched main at `ac91720ec405710693ddc46a3eac73eeeec265b0` and `tools/test_forgotten_shareholders_evidence.py` before editing.
- Exact-SHA site-check run [51310257399](https://github.com/ashubagri/Varta/actions/runs/51310257399) failed in the 177-test suite. The failing Lok Sabha crosswalk row VFS-0021 explicitly says “Name spacing differs; verify exact legal name/CIN before merging.” The test did not include this valid non-identity limitation wording.
- Changed only the test's accepted limitation vocabulary to include “name spacing differs”; retained the separate requirement to verify exact legal name/CIN. No production code, issuer mapping, source records or personal data changed.
- Test repair commit: `e1e0a1657db5c0a7949451e18b2ae4e0095432fa`.
- On parent SHA `ac91720ec405710693ddc46a3eac73eeeec265b0`, Finder live acceptance [51310257441](https://github.com/ashubagri/Varta/actions/runs/51310257441) passed and GitLab mirror [51310257451](https://github.com/ashubagri/Varta/actions/runs/51310257451) passed. Site checks [51310257399](https://github.com/ashubagri/Varta/actions/runs/51310257399) failed at the Python suite before HTML/mobile/privacy browser steps. The live acceptance workflow waited for the Pages deployment and passed its published Finder journey on that parent SHA.
- New exact-SHA checks, Pages deployment and Finder live acceptance for `e1e0a165...` remain to be verified. No green result is claimed for this new SHA.
- Independent human review issue #128 remains open with no reviewer sign-off. The 39-register audit and primary issuer/security lineage gates remain incomplete; no acceptance claim is made.
- Next: inspect exact-SHA site-check logs for `e1e0a165...`; if green, proceed to the next individually open register audit. Preserve unresolved legal identity/security conflicts and keep the independent-review gate open.

## 23-Dec-2026 17:30 IST — latest exact-SHA assertion repair

- Re-fetched the main-branch test file immediately before editing. Parent SHA was `850325ee46707b7a5c8a8b97f9bc4f507402f3c1` (confirmed by the exact-SHA GitHub Actions checkout log for site-check run [51321795470](https://github.com/ashubagri/Varta/actions/runs/51321795470)).
- Site checks [51321795470](https://github.com/ashubagri/Varta/actions/runs/51321795470) failed in the 177-test Python suite. The sole failure was a stale assertion for VFS-0021: the row explicitly says `Name spacing differs; verify exact legal name/CIN before merging`, while the test's fallback still required the word `historical`.
- Changed only `tools/test_forgotten_shareholders_evidence.py`: added a dedicated branch requiring `verify exact legal name/cin` for the spacing-variant row. No product code, issuer data, lineage mapping or personal data changed.
- Implementation commit: `80ee6e94e892b9bef41f7dc76455d0c72062bd2e`.
- On parent SHA `850325e...`, Finder live acceptance [51321795486](https://github.com/ashubagri/Varta/actions/runs/51321795486) passed and GitLab mirror [51321795438](https://github.com/ashubagri/Varta/actions/runs/51321795438) passed. Site checks failed before HTML, sitemap, mobile and privacy browser steps. The workflow list did not return a Pages deployment run for that SHA.
- Fresh exact-SHA site checks, Pages deployment and Finder live desktop/mobile acceptance are required for the implementation and subsequent handoff commits. No pass is claimed for the new SHA.
- Current known release blockers remain: 9 register files were marked OPEN in the 16:01 audit snapshot; primary-source issuer/security lineage conflicts remain; independent human review issue #128 is open and unassigned with no signed report; explicit user acceptance is absent.
- Next: inspect exact-SHA runs for this repair; if site checks pass, continue the next source-level OPEN register audit. The project owner must nominate/arrange an independent reviewer for issue #128. Do not declare acceptance or start the Investor Recovery Workspace until all Finder gates pass.
