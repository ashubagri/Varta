# VARTA — Master Progress & Cross-Device Handover

**Last verified snapshot:** 19 December 2026  
**Repository:** https://github.com/ashubagri/Varta  
**Live site:** https://ashubagri.github.io/Varta  
**Canonical branch:** `main`  
**Purpose:** One durable, source-backed project status record for work across ChatGPT on Android and Windows.

> This file is a coordination and status snapshot. It is not proof that every feature, issuer identity, filing, or deployment is complete. Update it only from inspected repository state and verifiable evidence.

## 1. Non-disturbance rule for ChatGPT conversations

- Existing ChatGPT conversations on Android and Windows are outside this document and must remain untouched.
- Do not move, delete, rename, archive, merge, rewrite, or reorganise any ChatGPT conversation as part of VARTA handover.
- This file is a separate GitHub artifact. Creating or updating it does not modify ChatGPT chat history.
- Continue using existing conversations as the user prefers. This file provides a common handover point when a new or different conversation is used.

## 2. Source-of-truth hierarchy

1. **GitHub `main`:** committed website code, datasets, research evidence, tests and this progress record.
2. **Evidence files and registers:** source-backed details, provenance, statuses and limitations.
3. **ChatGPT conversations and Project:** working discussions and instructions; not a substitute for committed repository state.
4. **Live website and CI:** deployment and runtime state must be checked independently; a successful commit does not itself prove deployment.

## 3. Latest repository checkpoint

- Latest inspected commit before this document was created: `8023256476a0c5c2366ef5cbb15744fe9c44bbb6`.
- Commit message: **Add eight primary CSE May–June 2026 lifecycle events**.
- Commit: https://github.com/ashubagri/Varta/commit/8023256476a0c5c2366ef5cbb15744fe9c44bbb6
- Latest repository tree was inspected on `main`; this document is a new additive file. No existing source file is being replaced.
- After this file is committed, record the new commit SHA here at the next status refresh.

## 4. Current project status — evidence-based snapshot

### 4.1 Forgotten Shareholders research

**Latest evidence batch:** `data/forgotten-shareholders/research/cse-may-june-2026-delisting-events-2026-12-19.md`

- Eight one-page primary CSE notices were reviewed: seven voluntary-delisting events and one suspension-revocation/admission event.
- These verify the exchange events stated in the notices only. They do not by themselves establish issuer CIN, ISIN continuity, successor securities, corporate actions, IEPF status, RTA, claim route or individual entitlement.
- The CSE notice header CIN belongs to the exchange, not the issuer; it must not be assigned to issuer identity records.

### 4.2 Annual-report workqueue

Source: `data/forgotten-shareholders/issuer-year-coverage.csv`

Latest direct CSV recount:
- Total issuer-year rows: **352**
- Reviewed: **16**
- Restricted / login or paid access required: **5**
- Not yet checked: **331**

The queue contains 352 rows, not the originally planned 350, because additional period-specific rows were retained. Do not silently remove or merge the extra rows. A row counts as reviewed only where the actual report was retrieved and reviewed under `ANNUAL-REPORT-IEPF-REVIEW-PROTOCOL.md`.

### 4.3 IEPF workqueue

Source: `data/forgotten-shareholders/iepf-issuer-filing-index.csv`

- Total issuer/form rows: **150**
- Rows with an issuer-specific original IEPF-2/IEPF-4 filing captured and verified in this register: **0**
- All 150 currently state that the original issuer-specific filing is not verified/captured.

A public issuer disclosure is not automatically an original MCA filing. A failed search is not proof that no filing exists. Never copy investor-wise IEPF-4 data or personal shareholder information into this public repository.

### 4.4 MCA Company Master / OGD importer

Source: `data/forgotten-shareholders/ogd-sync-status.json`

Latest recorded scheduled run:
- Run ID: `50424913580`
- Outcome: `success_noop_all_issuers_checkpointed`
- Existing candidate cohort: **70 names**
- Issuer rows processed in that run: **0**
- All 70 input candidates already had completed checkpoints; no API issuer query was made in that run.
- Scope is the 70-name SEBI 1999 starter cohort, **not** the full historical BSE/NSE universe.
- The OGD resource states underlying data through **3 November 2023**. Catalogue metadata updated on 13 October 2026 is not a new underlying-data cutoff.

This is a successful no-op against the existing checkpoint, not national ingestion. Do not describe it as a full national MCA sync.

### 4.5 Identity, exchange lifecycle and successor mapping

- Keep the original 70-name SEBI cohort distinct from the separate CSE 217-company notice population and other exchange research leads.
- Candidate identity rows and name matches are not automatically verified legal identities.
- Resolve CIN and legal-name history with primary MCA/issuer evidence before attributing filings.
- Keep suspension, revocation/restoration, voluntary delisting, compulsory delisting, dissolution and insolvency as separate dated events.
- Do not infer ISIN continuity, a successor issuer, corporate-action entitlement or a claim route from similar names or exchange labels alone.

### 4.6 Website, CI and deployment

At the time of the last checkpoint inspection for commit `8023256476a0c5c2366ef5cbb15744fe9c44bbb6`:
- GitLab mirror run **50449655806**: completed successfully.
- VARTA site-check run **50449629421**: in progress.
- No deployment or live-site success is claimed from an in-progress check.
- Re-check the workflow against the latest commit after this file is committed, then verify GitHub Pages/live URLs separately.

Existing repository pages and tools include the main knowledge sections and shareholder research interfaces such as the company history tracker, corporate-action calculator, certificate decoder, claim assistance and IEPF filing index. Their presence in the repository does not by itself certify feature completeness, production readiness or data completeness.

## 5. Priority work — next actions

1. **Validate the latest commit:** inspect site-check and GitLab mirror runs for the new commit; wait for completion; investigate any failure.
2. **Verify deployment:** confirm GitHub Pages deployment and open the live homepage plus key shareholder pages. Record exact URLs and test results.
3. **Continue legal identity resolution:** use primary MCA, exchange and issuer evidence; preserve conflicts; do not auto-merge names.
4. **Annual reports:** continue the 352-row register using the actual report and page-level evidence. Keep restricted and unchecked rows distinct.
5. **IEPF:** continue the 150 issuer/form checks only after identity gates; distinguish original filings from issuer disclosures and inaccessible portal data.
6. **National MCA expansion:** establish lawful, documented national data coverage and reconcile source vintage, resource IDs, API pagination, checkpoints and duplicates. The 70-name candidate checkpoint is not the national result.
7. **Corporate actions and successor securities:** require primary scheme, exchange, issuer, RTA or depository evidence before linking securities or calculating shareholder wealth history.
8. **Product features:** validate each public tool with tests, data provenance, privacy review and clear limitations before marking it complete.

## 6. Cross-device handover protocol

Use the same protocol from Android and Windows:

### Before starting
1. Open https://github.com/ashubagri/Varta and select `main`.
2. Refresh and inspect the latest commit; never rely on an old SHA.
3. Read this file and the latest relevant dated handoff under `data/forgotten-shareholders/handoffs/`.
4. Check GitHub Actions for any in-progress run or failure.
5. Select a workstream and use disjoint files or a separate branch if another stream may be editing.

### Before committing
1. Fetch/inspect `main` again and reconcile newer changes.
2. Preserve other work; do not force-push.
3. Run relevant tests and source/evidence checks.
4. Commit the evidence/code and a dated handoff in the same coherent batch.
5. Update this master file with exact counts, evidence links, test results and the new commit SHA.
6. Verify the resulting commit and workflow state.

### Session handover prompt
Use this text in any existing or new VARTA conversation when resuming work:

> Read `MASTER-PROGRESS.md` from the latest GitHub `main`, then inspect the latest relevant handoff and current repository commit. Continue only from the next verified pending action. Do not repeat completed work, do not claim unverified results, do not disturb or reorganise any ChatGPT conversations, and update the repository handoff after substantive work.

## 7. Evidence and privacy controls

- Prefer official MCA, IEPFA, SEBI, BSE, NSE, NSDL, CDSL, issuer/RTA, court, NCLT and IBBI sources.
- Record source title, exact URL, publication/effective date, retrieval date, page/row and evidence class.
- Preserve conflicts and source limitations. Do not turn missing search results into a negative legal conclusion.
- Keep investor names, joint-holder/family details, addresses, PIN-linked identities, PAN, Aadhaar, folios, DP/client IDs, bank details, signatures, certificate images, OTPs and credentials out of the public repository.
- Do not bypass CAPTCHAs, access controls, paid portals or private RTA systems.
- Never promise recovery or individual entitlement based only on a historic listing, delisting, name match, aggregate IEPF disclosure or successor-company hypothesis.

## 8. Status vocabulary

Use only explicit, evidence-backed states:
- **Completed / verified:** the specified artifact or test was inspected and passed.
- **In progress:** work or a workflow is actively running.
- **Pending:** not yet performed.
- **Blocked / restricted:** access, source or permission prevents completion.
- **Conflicting:** primary or credible records disagree and the conflict remains open.
- **Not applicable:** supported by dated legal evidence.
- **Not verified:** insufficient evidence; do not imply success or failure.

---

**Maintenance rule:** Update this file after each substantive VARTA batch. Keep dated detailed evidence in the relevant research file and dated execution handoff; this master file should remain concise enough to resume the whole project from either device.


## 9. Verified Case Intelligence checkpoint — 19 December 2026

**Latest inspected `main` SHA at checkpoint:** `04cc58b2a83a12ae6edc3c20c37e121d0c406a08`  
**Commit:** https://github.com/ashubagri/Varta/commit/04cc58b2a83a12ae6edc3c20c37e121d0c406a08  
**Case Intelligence foundation PR:** [#99 — merged](https://github.com/ashubagri/Varta/pull/99)  
**Merged commit:** `04cc58b2a83a12ae6edc3c20c37e121d0c406a08`

### Completed and verified in this batch
- Added `data/forgotten-shareholders/case-intelligence/README.md` (workflow and privacy boundary).
- Added `data/forgotten-shareholders/case-intelligence/case-record.schema.json` (case, evidence, issuer links, holding/dividend events, objections, authority routes and controlled actions).
- Added `data/forgotten-shareholders/case-intelligence/evidence-ledger-template.csv`.
- Added `tools/case_intelligence.py` and two synthetic test modules.
- PR #99 merged after latest-head CI success: 117 Python tests; 173 HTML files and local links checked; 162 unique sitemap URLs validated; 87 responsive page/viewport checks across 29 pages and three widths; nine recovery-journey smoke checks.
- No client identifiers, certificates, folios, addresses, signatures, bank details, private correspondence or investor-wise IEPF schedules were committed.

### Current workflow state at this checkpoint
- Main-branch VARTA site-check run **50466420618**: queued at last inspection; this is a post-merge push check, not yet a pass.
- GitLab mirror run **50466420646**: in progress at last inspection.
- CodeQL run **50466420777**: queued at last inspection.
- Live GitHub Pages verification: **not verified**. Direct page opens failed in the available web retrieval; do not infer deployment from merge or CI.
- Open PR **#98** remains open and must be reviewed separately; do not assume it was merged.
- Existing MCA OGD state remains a completed 70-name checkpoint/no-op, not a fresh national import. Preserve the source vintage limitation already recorded above.

### In-flight files and boundaries
- Case Intelligence files listed above are merged on `main`; no unmerged Case Intelligence code remains from PR #99.
- Private client case records and source documents remain outside the public repository.
- Case B ₹17,019 remains **unidentified** until its original company-wise source/issuer identifier is supplied and verified. Do not attribute it to another issuer by name or address similarity.
- Case A and Case B remain anonymised acceptance scenarios only in public code.

### Next actions
1. Re-check main-branch site-check, GitLab mirror and CodeQL runs for the merged SHA; record final conclusions.
2. Verify the live Pages homepage and case-intelligence URLs independently once deployment is complete.
3. Review open PR #98 and merge only after its evidence and latest CI are checked.
4. Continue implementation from the schema into private storage/security architecture, OCR with human review, provenance, audit/retention and dossier generation. Do not accept live client uploads before security controls are built and reviewed.
5. Continue issuer identity and IEPF work only with primary issuer-level evidence; retain unresolved states.

**Cross-device resume instruction:** fetch the newest `main` SHA first, read this section and the dated handoff `data/forgotten-shareholders/handoffs/2026-12-19-case-intelligence-foundation.md`, then continue from the first unfinished action. The SHA above is the verified checkpoint for this update, not a permanent substitute for fetching `main`.


## 10. Case dossier template checkpoint — 19 December 2026 17:50 IST

**Latest inspected main SHA before this handoff:** `0bdb0a78ae2049c06e020427a431e2f8fa66da06`  
**PR #102:** [merged](https://github.com/ashubagri/Varta/pull/102)  
**Merge commit:** [`0bdb0a78ae2049c06e020427a431e2f8fa66da06`](https://github.com/ashubagri/Varta/commit/0bdb0a78ae2049c06e020427a431e2f8fa66da06)

### Completed in this batch
- Added `data/forgotten-shareholders/case-intelligence/claim-dossier-template.md` (120 lines; blank controlled template only).
- Covers chronology, issuer/security identity, page/row evidence index and SHA-256, ownership/corporate-action calculations versus independently verified allotment, FY dividend/IEPF ledger, registrar objections, unidentified amounts, authority routing, discrepancies, document checklist, draft representation, human approval and provenance limitations.
- PR #102 site-check run **50482073229** completed successfully before merge.
- PR #102 was one commit ahead and zero behind `main` at review; patch inspected; no client data included.

### Current repository checkpoint
- Latest main commit at this handoff: `0bdb0a78ae2049c06e020427a431e2f8fa66da06`.
- PR #101 security architecture is merged; PR #102 dossier template is merged.
- Main push workflow results for the immediately preceding main SHA `2ab912a4832ab21dbfef849b8459e9df1c7ce28c`: VARTA site checks **50482035573** success; GitLab mirror **50482035596** success; duplicate mirror run **50482065656** cancelled.
- PR #102 validation: site-check **50482073229** success.
- A fresh push-run listing for merge commit `0bdb0a78ae2049c06e020427a431e2f8fa66da06` returned no runs at the time of this handoff; re-check after merge. Do not infer post-merge deployment from the PR check.

### Open research PRs requiring reconciliation
- PR #98 Nexome dividend approval: open; verify latest base and fresh CI before merge.
- PR #90 CSE 2026 issuer lifecycle batch: open; inspect source evidence and base.
- PR #89 Kabra Steel identity reconciliation: open; inspect source evidence and base.
- PRs #83, #81, #80, #79, #78, #77 and #76: open CSE evidence batches; reconcile each against current main before any merge.
- PRs #40 and #41 are Dependabot workflow dependency updates; review separately.

### Product status and next actions
1. Re-check workflows for merge commit `0bdb0a78ae2049c06e020427a431e2f8fa66da06`, including site checks, Pages deployment and mirror; independently open live URLs when possible.
2. Implement a dossier generator that consumes validated evidence-ledger records and refuses unsupported issuer attribution, missing provenance, or unverified allotment claims.
3. Add synthetic tests for Case A registrar-ledger reconciliation and Case B's three independent amount leads; preserve explicit unidentified status until primary issuer evidence exists.
4. Continue private storage/OCR design only behind authentication, encryption, access, audit and retention gates. No real client uploads in public Git or an unreviewed live feature.
5. Refresh this file from latest main before each subsequent update; this section is a checkpoint, not a substitute for fetching main.

**Privacy:** no client names, folios, certificate/distinctive-number identifiers, addresses, signatures, bank details, personal correspondence or investor-wise IEPF records are present in this handoff.


## 11. MCA access classification and generator reconciliation — 19 December 2026, 20:03 IST

**Latest main inspected at run start and before edits:** `8bcb077076d4d3eb862a8394e30054ca7942c8d1` (MCA OGD candidate refresh / sync status). This batch is based on that exact commit; no force-push or overwrite.

### New official source finding
- Added the MCA Corporate Data Management Portal's 20-Nov-2026 Data Framework Datasets catalogue to `data/forgotten-shareholders/research/official-mca-iepf-source-register.md`.
- The catalogue labels the IEPF-2 Corporate Entity and Compliance Master, IEPF-1 Financial Transaction and Remittance Details, and IEPF-4 Share Transaction Details as **Restricted Access (CAT-3)**.
- The IEPF-4 dataset description includes investor personal identifiers and holding/benefit details. This reinforces the public/private boundary: do not build public investor-row scraping or indexing. CAT-3 is a catalogue access classification; it does not imply VARTA has access or that all historical public issuer-level records are unavailable.
- Added the current MCA IEPF-5 claimant FAQ as a workflow reference: online form, SRN, company/bank intimation, physical document dispatch and postal receipt step. Re-verify live portal instructions before any client action.

### Dossier generator PR #105 — do not merge as-is
- PR #105 head: `71c8895469b5eef604b3a7b5d8674fca9aaa1e85`; files `tools/case_dossier.py` (130 lines) and `tools/test_case_dossier.py` (87 lines).
- Its PR site-check run **50493415477** passed.
- Since the latest main moved to `8bcb077076d4d3eb862a8394e30054ca7942c8d1`, comparison reports PR #105 **2 commits ahead / 1 behind (diverged)**. The OGD refresh is a newer main commit. Rebase/recreate the implementation on latest main, rerun tests and CI; do not merge stale branch based on old green CI alone.
- Code-review caution: the initial renderer emits selected free-text fields such as lead missing-link and objection next-action. Before production use, apply strict output allowlists and sanitisation so private claimant text cannot leak into a generated public artifact. Renderer remains a draft-only library, not secure storage or an operational client service.

### Handoff PR #106
- Head `7da6d1e32eaa560160d2af399d1a4343aeea28bf`; its site-check **50493441073** passed.
- PR #106 is also 1 commit ahead / 1 behind after the OGD refresh. Its handoff is stale; replace with a fresh checkpoint based on latest main rather than merging stale handoff text.

### Open queue observed
PR #98, #90, #89, #83, #81, #80, #79, #78, #77, #76, #40 and #41 remain open alongside #105 and #106. Inspect each against latest main before merging; no conclusions about their current checks are inferred from old results.

### Next actions
1. Recreate PR #105 on latest main, harden output allowlists, and run its five synthetic tests plus full VARTA CI.
2. Add synthetic Case A tests for registrar ledger reconciliation and historical allotment evidence; add Case B tests preserving three independent amount leads and explicit unidentified issuer.
3. Keep investor-level MCA records out of public Git and public search; integrate only lawful issuer-level data and source metadata.
4. Recreate a fresh handoff from the latest main SHA after the next validated merge.

**Privacy:** no client records, investor rows, personal identifiers or private source documents are included in this batch.


## 11. 22:06 IST automation checkpoint — 19 December 2026

**Latest main SHA:** `df8b7e41de2f7ba600e4310d624e38aae80f55cf`  
**Merged PR #108:** [Harden Case Intelligence dossier output privacy](https://github.com/ashubagri/Varta/pull/108)  
**Merge commit:** [`df8b7e41de2f7ba600e4310d624e38aae80f55cf`](https://github.com/ashubagri/Varta/commit/df8b7e41de2f7ba600e4310d624e38aae80f55cf)

### Work verified in this run
- Fresh MCA CDM catalogue search reconfirmed IEPF-2, IEPF-1, IEPF-4 and IEPF-5 are listed CAT-3 Restricted Access in the catalogue dated 20-Nov-2026. IEPF-4 description includes investor identity and securities holding fields. Public portal: https://www.mcacdm.nic.in/company-master-details ; catalogue: https://mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf (PDF pages 1–5; catalogue date 20-Nov-2026; retrieved 19-Dec-2026).
- The same catalogue lists Company Master Dataset as CAT-1 Open Access and Strike-off/Restoration Dataset as CAT-1; use public/accessible master and lifecycle sources where permitted, not restricted investor datasets.
- Main push workflow listing for prior main SHA `511d37876ba3f5b3e0548106f7b23b762289e3cc`: VARTA site checks run **50505733425** success; GitLab mirror runs **50505733432**, **50505745550**, **50505803155** success.
- PR #108 site-check **50505779224** completed successfully before merge.
- PR #109 site-check **50505810934** completed successfully on its head, but PR #109 is now one commit behind and diverged after PR #108 merged. Do not merge stale PR #109. Its only changed file is `MASTER-PROGRESS.md`; supersede with a fresh handoff from current main.

### PR #108 implementation
- `tools/case_dossier.py`: 140 lines; allowlisted Markdown renderer; does not render arbitrary free-text fields, OCR text, claimant names, addresses, folios, vault references or objection narratives; keeps unidentified issuer status and calculated-only entitlement distinct from verified allotment.
- `tools/test_case_dossier.py`: 83 lines; six synthetic tests for draft/approval, unidentified issuer, calculated-only entitlement, invalid privacy class, private-field/free-text omission and unsafe token injection.
- PR #108 merged with squash commit above. The six tests were added and the PR site-check passed; a dedicated test command/result was not separately exposed in the workflow summary, so do not report six Python tests as independently executed unless confirmed by logs.

### Current open/in-flight state
- PR #109 is stale/diverged; supersede with this handoff.
- PR #105 is stale/diverged and superseded by merged PR #108.
- PR #106 is stale/diverged and superseded by this handoff.
- Older research PRs #98, #90, #89, #83, #81, #80, #79, #78, #77, #76 and dependency PRs #40/#41 remain open and require individual base/evidence/CI reconciliation.

### Next actions
1. Verify main-push site-check, GitLab mirror, CodeQL and Pages deployment for `df8b7e41de2f7ba600e4310d624e38aae80f55cf`; the fresh push-run query returned mirror successes and site-check success for prior SHA `511d378...`, but no run yet for `df8b7e41de2f7ba600e4310d624e38aae80f55cf` at inspection time.
2. Build synthetic Case A and Case B acceptance fixtures/tests against the renderer and evidence schema, including three separate amount leads and no issuer attribution for an incomplete amount.
3. Integrate renderer with validated evidence ledger; do not output private free text or OCR content.
4. Build primary-evidence issuer identity and corporate-action reconciliation; keep source vintage and lifecycle event types distinct.
5. Keep real client storage disabled until authentication, encryption/key management, tenant/case isolation, audit, retention/deletion and security review are implemented.

**Privacy:** no client names, folios, certificate/distinctive-number identifiers, addresses, signatures, bank details, personal correspondence, investor-wise IEPF rows or OCR content are included.


## 12. Issuer-research coverage audit — 19 December 2026

**Audit file:** `data/forgotten-shareholders/research/issuer-research-coverage-audit-2026-12-19.md`  
**Audit commit:** `9dd1069bf5449aff3524f166df78e1c08bd70d4b`  
**Main SHA at audit:** `259773bfe8b737aec2896431dd39714ff756f1cd`

### Newly reconciled register counts
- CSE notice cohort: 217 distinct notice IDs.
- MCA candidate CSV: 228 candidate rows across those 217 IDs; 11 IDs have two candidate rows. These are alternatives, not extra issuers.
- Candidate outcomes: 19 exact-name candidate rows; 100 alias-variant candidate rows; 109 no-match rows. All require further legal-identity verification; none of these counts is a verified identity total.
- Issuer verification register: 124 rows; security-history register: 102 rows.
- Annual-report workqueue: 352 rows; 16 reviewed; 5 restricted; 331 not yet checked.
- IEPF issuer/form index: 150 rows; zero original issuer-specific filings currently captured/verified in that index. This is not proof that companies have not filed.

### Deployment and automation checkpoint
- GitHub Pages deployment for main SHA `259773bfe8b737aec2896431dd39714ff756f1cd`: run 50522963852 success.
- VARTA site checks: run 50522965065 success.
- GitLab mirror: run 50522965025 success.
- Public homepage discoverable at https://ashubagri.github.io/Varta/index.html.
- Google Search Console indexing remains unverified; successful Pages deployment is not proof of Google indexing.

### Immediate next actions
1. Resolve 11 multi-candidate CSE notice IDs using primary MCA name/CIN history.
2. Manually research 109 no-match IDs without lowering identity-matching standards.
3. Verify 19 exact-name and 100 alias candidates against primary legal-identity evidence.
4. Increase actual annual-report reviews from 16/352; keep 5 restricted and 331 unchecked rows explicit.
5. Continue issuer-level IEPF-2 and public disclosure checks only after identity resolution; do not access or republish restricted investor-level IEPF-4 records.
6. Build the lawful national issuer denominator separately from the 217-company CSE cohort; the existing 70-name starter cohort and 2023-11-03 OGD snapshot are not national historical coverage.

**Completion status:** not complete. Website deployment and site checks are verified for the SHA above; national issuer coverage, identity resolution, annual-report review, IEPF verification, security histories, Google indexing and secure client intake remain outstanding. Unknown and restricted records must remain clearly classified, not counted as complete.


## CIN/name-event normalizer implementation — 20 December 2026 01:06 IST

**Latest main inspected before branch:** `1fcb0d39a053cdba537c90f1afb54259a4ad521d`  
**Branch:** `feature/cin-name-event-normalizer-20261220`  
**Branch is currently 3 commits ahead / 0 behind main.**

### New implementation files
- `tools/normalize_mca_identity_events.py` — commit `b4a53e7bf6f717c52ca48c6c7dc59af5a898aa17`.
- `tools/test_normalize_mca_identity_events.py` — commit `df444401a6df2d80d6ce94b5cbdbfe1567a9f93e`.
- `data/forgotten-shareholders/research/mca-open-identity-datasets-integration.md` — commit `02e2099011a83e860d2dbcdb2558c0cffef44d83`.

The adapter is allowlist-based, hashes its input, retains raw dates and source vintage, requires an explicit parseable effective date, never promotes proposals to effective names, and flags multiple effective names for one CIN/date as a conflict. Six offline synthetic tests cover proposal/effective separation, invalid dates, missing/invalid CIN, conflicting effective names, multiple historical names, and source hashing/output-field allowlisting. Tests have not yet been run in this tool session; PR CI is required before merge.

### Research update
MCA CDM catalogue dated 2026-11-20: Company Master and Name Reservation/Name Change are CAT-1; Share Capital Alteration is CAT-1; Merger/Amalgamation/Arrangement is CAT-2 registered; Securities Allotment and Shareholding & Members are CAT-3 restricted. Catalogue volumes are not verified VARTA coverage. No restricted data accessed or ingested. Official sources and limitations are recorded in the new research file.

### PR reconciliation
PR #114 is stale/diverged (2 ahead / 1 behind, mergeable false). Its research was re-authored on the current main in the new branch with additional share-capital and merger access classifications. Do not merge #114 as-is; close it after the replacement PR is open and verified.

### Next actions
1. Open PR from this branch; run full site checks and offline unittest discovery.
2. Fix any failures before merge; do not claim the tests pass until CI reports success.
3. After merge, obtain a permitted CAT-1 export and inspect schema/vintage; no CAPTCHA bypass.
4. Integrate normalized issuer events with exchange/security lifecycle as a separate evidence layer.
5. Continue keeping private claimant data and restricted investor-wise IEPF rows out of public GitHub.

**Current main checkpoint at start of this batch:** `1fcb0d39a053cdba537c90f1afb54259a4ad521d`. Fetch latest main again before any further edit or merge.


## 20 December 2026 — 02:10 IST overnight execution checkpoint

**Latest main SHA at checkpoint:** `7461887cd83b36189b44d1ff51d55b049c2ca0ea`  
**Latest merged change:** PR #116, strict MCA event-date parsing. Merge commit: `7461887cd83b36189b44d1ff51d55b049c2ca0ea`.

### Completed work since the previous checkpoint
- CIN-keyed MCA issuer name-event normalizer is on main (`cdee97860915b410f8e84bb9d3a614e1ab4158a6`): allowlisted issuer-level fields, source-file SHA-256, raw date retention, source vintage, proposal/effective separation, and conflicting same-CIN/date effective-name events flagged rather than selected.
- Strict date parsing merged via PR #116 (`7461887cd83b36189b44d1ff51d55b049c2ca0ea`). Accepted formats are complete ISO YYYY-MM-DD, DD-MM-YYYY and DD/MM/YYYY only; trailing text is rejected.
- The normalizer's seven offline synthetic unit tests were executed manually in an isolated Python temporary directory during this run: **7 passed, 0 failed**. PR #116 site workflow **50536219479** passed compile, HTML/local links, sitemap and mobile/tablet browser checks. That workflow did not itself run unittest discovery; the seven-test result is the separate manual run.
- Latest main push workflow runs at inspection: VARTA site checks **50537259621 queued**; GitLab mirror **50537259642 queued**. Earlier main site check **50536183015** and mirror **50536182988** for the immediately preceding normalizer commit succeeded; duplicate mirror run **50536190946** was cancelled.
- PR #109 is stale and diverged: 1 commit ahead / 9 behind latest main, mergeable false. Do not merge as-is; replace with this current handoff.

### MCA data-access research / limitations
- MCA CDM catalogue vintage recorded as 2026-11-20 in `data/forgotten-shareholders/research/mca-open-identity-datasets-integration.md`.
- CAT-1 Company Master and Name Reservation/Name Change datasets are the intended public identity inputs; Share Capital Alteration is also catalogued CAT-1.
- Merger/Amalgamation/Arrangement records are catalogued CAT-2 registered; Securities Allotment and Shareholding & Members are CAT-3 restricted. No restricted dataset was accessed or ingested. Catalogue volumes are not VARTA coverage counts.
- Existing 2023-11-03 OGD snapshot is not a current national denominator. Existing issuer research and annual-report/IEPF workqueues remain incomplete and must retain explicit not-checked/restricted/unresolved statuses.
- Official MCA current portal pages were also reviewed: Find CIN exposes current and old-company-name search fields but uses CAPTCHA; no CAPTCHA bypass is permitted. MCA master data is described as based on company eForms. Official references: https://www.mca.gov.in/content/mca/global/en/mca/fo-llp-services/findCinFinalSingleCom.html and https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf#page=24.

### Open PR state at checkpoint
- PR #109 old handoff: open but stale/diverged (1 ahead / 9 behind); replace, then close it.
- PR #98 Nexome FY2025-26 dividend approval: open; verify base and fresh CI before merge. Actual payment and individual entitlement remain unverified.
- PR #90 CSE lifecycle events; PR #89 Kabra Steel; PRs #83, #81, #80, #79, #78, #77, #76 CSE evidence batches: open; reconcile individually to current main and revalidate primary sources.
- PR #40 and #41 Dependabot updates: review separately.
- PR #116 strict-date fix is merged; do not leave it in active queue.

### Next actions
1. Re-check main workflows **50537259621** and **50537259642**; verify Pages deployment independently where possible.
2. Create/merge this updated handoff PR, then close stale PR #109.
3. Integrate the CIN normalizer with exchange/security lifecycle as a separate evidence layer; keep name-effective dates distinct from listing, suspension, revocation/restoration, delisting and relisting dates.
4. Obtain and inspect only a permitted CAT-1 Company Master/Name Change export, documenting export date, schema, vintage and hash; do not bypass CAPTCHA or use CAT-3 restricted shareholder data.
5. Continue the evidence-gated dossier generator and synthetic Case A/B acceptance coverage; require verified issuer identity, separately evidenced allotment and human approval.
6. Preserve Case B's ₹17,019 amount as unidentified until the original company-wise filing or another primary issuer identifier is supplied. Do not match on name/address similarity.

**Privacy:** no claimant names, folios, certificate/distinctive-number identifiers, addresses, signatures, bank details, personal correspondence or investor-wise IEPF rows are included in this public handoff.


## Case-level lead validation reconciliation — 20 December 2026 04:00 IST

- Latest main fetched before branch creation: `be0e6230cbab7b00bd079f9df1918e0eb14ba4f1` (MCA OGD candidate refresh).
- Previous PR #118 was based on `49b795161dda08cd264ec04360071feae2846404` and diverged from current main by one commit. Its site-check run `50542840349` passed HTML/mobile checks and Python compilation, but that workflow did **not** run unittest discovery. The old PR is not merged.
- Recreated the narrowly scoped fix on branch `fix/case-lead-validation-on-latest-main-20261220` from latest main. Changed only `tools/case_intelligence.py` and `tools/test_case_intelligence.py`; the change calls `validate_lead()` for each lead inside `validate_case_record()` and adds a synthetic regression test that rejects an unidentified lead carrying an issuer entity reference.
- No client data or restricted investor records are included.
- Targeted Python unittest execution remains required; site-check/compile alone is not proof of test execution. Run the full suite before merge.
- Official MCA catalogue lookup on 20-Dec-2026 reconfirmed Name Reservation & Name Change (CAT-1), Share Capital Alteration (CAT-1), Merger/Amalgamation/Arrangement (CAT-2), and IEPF-1/2/4/5 (CAT-3). Source: https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf, retrieved 20-Dec-2026; see pages 1, 3–5. MCA Company Master CDM export UI displays CAPTCHA; no bypass attempted: https://mcacdm.nic.in/company-master-details.
- OGD Company Master resource page says updated 13-Oct-2026 but data only up to 03-Nov-2023; treat as stale baseline, not current national coverage: https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data (retrieved 20-Dec-2026).
- Next: run Python unit discovery on this branch, add an explicit CI step if needed, then reconcile/merge only after tests pass. Preserve the three independent synthetic amount leads and keep the ₹17,019 real lead unidentified pending primary issuer evidence.


## 13. Individual Wealth Finder — 21 December 2026 00:08 IST checkpoint

**Main SHA before this progress update:** `140596489bb8bcd306072227e0e420d0fe785449`  
**Prior code/data checkpoint:** `2bf994fb8b2e00d2f8cb3e664eb6a302aff75445`  
**New detailed handoff:** `data/forgotten-shareholders/handoffs/2026-12-21-individual-wealth-finder-acceptance.md`

### Current verification
- Latest main was fetched and inspected; the immediately preceding commit `2bf994fb8b2e00d2f8cb3e664eb6a302aff75445` only changed `data/forgotten-shareholders/ogd-sync-status.json`.
- That OGD refresh is `success_noop_all_issuers_checkpointed`: 70 starter-cohort candidates already checkpointed, zero issuer rows queried in the latest run. OGD's published underlying-data cutoff remains 3-Nov-2023; this is not national ingestion.
- GitHub Pages deployment for `2bf994fb8b2e00d2f8cb3e664eb6a302aff75445`: run **50663871975**, success.
- Main push workflow for that SHA: run **50663872602**, success.
- Previous full site-check run **50658087991** and live Finder Playwright run **50658087966** succeeded for code SHA `198a6fae050a65026b48ba3a2a525a5abf045119`, not the later OGD-only commit.
- Independent public content fetch on 21-Dec-2026 succeeded for both live URLs:
  - https://ashubagri.github.io/Varta/individual-wealth-finder.html
  - https://ashubagri.github.io/Varta/forgotten-shareholders.html
- Live content contains the Finder entry point, local-only optional clues, public issuer register disclosure, no-national-denominator limitation, Hindi/Marwari guidance, official MCA/IEPFA/depository hand-offs and distinct recovery paths. This fetch is not a separate interactive browser test.
- The 39 public registers and 2,821 mixed evidence/workqueue/metadata rows are the reported release snapshot. They are not 2,821 verified issuers or investor matches; no national denominator exists.

### Acceptance status
The deployed public-source Finder and official-verification guide are implemented and have passed the prior CI/live Playwright suite. Do **not** overstate this as an exhaustive nationwide personal-investor search. Re-run the full suite and live Playwright on the current main SHA. Confirm each required synthetic scenario has an explicit fixture/assertion, especially joint holders, physical folio, IEPF transfer, unpaid dividend, demat hand-off, missing/restricted data, false-positive candidate and deceased/legal-heir path. Keep private investor-level lookup on official services only. User acceptance remains pending.

### Priority and next action
Individual Wealth Finder remains the only active VARTA development priority. Fourteen unrelated open PRs were left untouched; no other feature, case dossier, research batch, automation or cosmetic work was advanced. Fetch latest main, inspect PRs/workflows, run exact-head tests and live verification, and update the handoff with the resulting SHA and blockers. No registrar contact, email, claim submission or representation was made.

**Privacy:** no real holder identifiers, private investor rows, folios, certificate numbers, addresses, signatures, bank details or private documents were added.

## 10. Individual Wealth Finder — sole active priority (21 December 2026)

**Main SHA before this master update:** 8bf09bb56a41126f57cf60614e4240350488313e
**Latest exact-SHA verification:** [live Finder acceptance run 50664555560](https://github.com/ashubagri/Varta/actions/runs/50664555560), [Pages deployment 50664554190](https://github.com/ashubagri/Varta/actions/runs/50664554190), [site checks 50664555503](https://github.com/ashubagri/Varta/actions/runs/50664555503), and [GitLab mirror 50664555563](https://github.com/ashubagri/Varta/actions/runs/50664555563) all succeeded against ee2c29ce82380a4558c0cb3b8783d93b51486cbf.

The Finder is the only permitted VARTA development workstream until all acceptance criteria pass. Do not advance unrelated PRs, cases, research, SEO/analytics, automation or cosmetic work.

**Current implementation boundary:** static browser-only private clue notes; public issuer/source CSV discovery by company clue; explicit official personal-verification hand-offs; no server-side personal data. Public source count is 39 fixed registers, not a national issuer denominator. The 2,821 mixed rows and 70-name OGD cohort must not be described as exhaustive national coverage.

**Outstanding acceptance blockers:** full required synthetic scenario matrix not yet demonstrated fixture-by-fixture; no validated national coverage denominator; personal name/family/address clues are not matched to private investor records; primary-evidence reconciliation for all historical issuer/successor/security links remains incomplete; no user acceptance recorded. Do not mark complete.

**Detailed current handoff:** [data/forgotten-shareholders/handoffs/2026-12-21-individual-wealth-finder-acceptance.md](data/forgotten-shareholders/handoffs/2026-12-21-individual-wealth-finder-acceptance.md). Official MCA/IEPFA source refresh and exact-SHA run details are recorded there.

**Next action:** inventory and close the missing Finder synthetic scenarios and coverage accounting. Re-fetch main before every edit, preserve concurrent work and unrelated PRs, rerun exact-SHA CI/Pages/live acceptance, and only then reassess completion. No other VARTA work may resume before acceptance.


## 14:29 IST — Individual Wealth Finder only

- Code checkpoint: `c00c925922a9a401814e42bedacfd95657fa3e1c`.
- Latest handoff: [2026-12-21 14:29 Individual Wealth Finder run](data/forgotten-shareholders/handoffs/2026-12-21-1429-individual-wealth-finder-run.md).
- Handoff commit: `5c53b583ea9b98c57774ad32be01c1904cc5d93e`.
- Files changed in this run: `individual-wealth-finder.html`, `tools/test_individual_wealth_finder_browser.py`, this handoff, and this master progress record.
- Finder page: genericized Hindi/Marwari company-history guidance, textarea styling, and complete privacy notice for holding-type and holder-status clues.
- Browser tests: synthetic input exercise for all 14 fixture scenarios; case-specific public example removed; privacy sentinels include select clues; Playwright uses select_option for select fields.
- Exact-head workflows for code SHA `c00c925922a9a401814e42bedacfd95657fa3e1c` were queued at 14:29 IST: site checks [50765559515](https://github.com/ashubagri/Varta/actions/runs/50765559515), Finder live acceptance [50765559523](https://github.com/ashubagri/Varta/actions/runs/50765559523), GitLab mirror [50765559524](https://github.com/ashubagri/Varta/actions/runs/50765559524). No latest-SHA Pages deployment or live verification is claimed yet.
- Acceptance remains **NOT ACCEPTED**. Remaining blockers: exact-head CI/deployment; per-register provenance/freshness and row-count audit; primary-source reconciliation of issuer/successor/security links; independent privacy, false-positive and accessibility review; final completion report and user acceptance.
- Keep all unrelated VARTA work paused. Do not resume until all ten Finder criteria pass.


## 21 December 2026 — Individual Wealth Finder final acceptance audit

- Audited code/data baseline: `8265d6ce6a0c064fc55bfeab83367d440758d986`.
- Exact-main GitHub Pages deploy: [50766294180](https://github.com/ashubagri/Varta/actions/runs/50766294180) — success.
- Exact-main live Finder acceptance: [50766295630](https://github.com/ashubagri/Varta/actions/runs/50766295630) — success.
- Exact-main site checks: [50766295446](https://github.com/ashubagri/Varta/actions/runs/50766295446) — success.
- GitLab mirror: [50766295713](https://github.com/ashubagri/Varta/actions/runs/50766295713) — success.
- Re-fetched and parsed all 39 configured Finder CSVs. Corrected snapshot: 2,837 rows (2,746 issuer/evidence/candidate/workqueue + 91 metadata), not 2,821. Configured direct-source URL fields populated for 2,299 rows; 454 configured fields are blank (13 rows have another URL column populated; 441 have no other URL recorded); 84 alias-candidate rows have no configured URL field. Date/provenance caveats are detailed in the final report.
- Historical lineage review: 12 successor/name events, 33 company-history events, 14 alias-evidence rows, 114 security-history rows and 136 issuer-verification records. Multiple links/statuses remain provisional, conflicting or without complete ISIN/depository continuity.
- Automated/internal privacy, false-positive and accessibility browser checks passed. No external independent human review has been obtained; do not mark that gate complete.
- Final report: [Individual Wealth Finder final acceptance report — 21-Dec-2026](data/forgotten-shareholders/research/individual-wealth-finder-final-acceptance-report-2026-12-21.md).
- Decision: **scope-limited technical acceptance only**. No exhaustive nationwide personal-investor discovery claim. Overall requested acceptance remains open until row-level provenance gaps, primary security-lineage conflicts and independent review are closed.
- Keep Individual Wealth Finder as the sole VARTA workstream; no unrelated feature, case, research, automation or cosmetic work advanced.


### 21 December 2026 — provenance-schema correction

- Re-audited all 39 configured Finder CSV URL fields: 2,299 configured URL fields populated; 454 configured fields blank; 84 alias-candidate rows have no configured direct-source URL field. Of the 454 blanks, 13 have another URL column populated and 441 have no other URL recorded.
- Added `provenance_status` and `varta_reviewed_on=2026-12-21` to issuer-year coverage, RTA contact directory, issuer identity evidence, issuer verification and issuer RTA contacts. Added the audit date to all 14 issuer-alias evidence rows.
- Corrected Finder metadata so issuer-alias evidence uses `varta_reviewed_on`, not `relationship_type`, as its date field.
- Missing sources remain explicit access blockers, workqueue-only or unresolved records; no URLs were invented.


### 21 December 2026 — primary-source security-lineage corrections

- Corrected NAME-0001 Indian Beverages → IB Infotech: SEBI DPS confirms 15-May-2000 legal name change and CIN L30006MH1987PLC045529; SEBI directory distinguishes active ISIN INE162901016 from Demat ISIN INE678B01013. Removed incorrect predecessor/successor ISIN mapping; INE555201016 is IB Industries Ltd.
- Updated NAME-0003 Suven → Cohance: merger effective 01-May-2025; name change 07-May-2025; NSE/BSE trading name change 19-May-2025; BSE scrip 543064 and equity ISIN INE03QK01018 retained. Old/current CIN mismatch is explicitly unresolved pending certified MCA history.
- Rebuilt the valid 114-row security-history base, added SEC-0115–SEC-0120 and corrected the ACC CIN. Security history now has 120 rows.
- Public independent-review request: [GitHub issue #128](https://github.com/ashubagri/Varta/issues/128); no reviewer sign-off claimed.


### 21 December 2026 — ACC and Infosys identity corrections

- Corrected ACC CIN across active identity, verification, alias, successor-event and security-history records from `L26940GJ1936PLC149771` to primary-source-confirmed `L26940MH1936PLC002515`. SEBI 2017/2022 filings conflict on former legal name but agree on 01-Sep-2006 effective change to ACC Limited; both variants retained as searchable leads. Current equity ISIN INE012A01025.
- Added separate Infosys historical SEBI ISIN directory records (FV Rs.10 and FV Rs.5) and current ISIN INE009A01021; no old-to-current ISIN link asserted.
- Rebuilt issuer-security-history from the last valid 114-row snapshot, corrected malformed appended records, and added six primary-source security rows (SEC-0115–SEC-0120). Total: 120 rows.
- Independent review request: [GitHub issue #128](https://github.com/ashubagri/Varta/issues/128).


### 21 December 2026 — exact-main verification after provenance and lineage corrections

- Code/data baseline: `62cb3a737f1fdcd100e9a9dd1db2f45bb6e1953b`.
- Exact-SHA Pages deployment: [50769109285](https://github.com/ashubagri/Varta/actions/runs/50769109285) — success.
- Exact-SHA live Finder acceptance: [50769111201](https://github.com/ashubagri/Varta/actions/runs/50769111201) — success; 390px mobile and 1366px desktop, official links, Hindi/Marwari and synthetic clue privacy checks passed.
- Exact-SHA site checks: [50769111291](https://github.com/ashubagri/Varta/actions/runs/50769111291) — success; 168 Python evidence tests, 87 responsive checks, nine recovery-journey smoke checks, 39-register Finder privacy/failure tests, HTML/local-link and sitemap validation passed.
- Exact-SHA GitLab mirror: [50769111351](https://github.com/ashubagri/Varta/actions/runs/50769111351) — success.
- Public independent-review request [issue #128](https://github.com/ashubagri/Varta/issues/128) remains open with no reviewer response. Do not mark independent review complete.
- Scope remains limited to public issuer-level evidence and official personal-verification handoffs; no exhaustive nationwide personal-investor discovery claim.


### 21 December 2026 — corrected final row totals and exact-main verification

- Final audited code/data baseline: `0589518f4685e08daa7021934f2deff49482014a`.
- Final 39-register mixed snapshot: 2,837 rows (2,746 issuer/evidence/candidate/workqueue + 91 metadata); 120 security-history rows. Configured source URLs populated: 2,299; configured URL fields blank: 454; 84 alias-candidate rows have no configured direct-source URL field.
- Exact-SHA Pages deployment: [50769982584](https://github.com/ashubagri/Varta/actions/runs/50769982584) — success.
- Exact-SHA live browser acceptance: [50769984902](https://github.com/ashubagri/Varta/actions/runs/50769984902) — success.
- Exact-SHA site checks: [50769984722](https://github.com/ashubagri/Varta/actions/runs/50769984722) — success; 168 Python evidence tests, responsive/browser and Finder privacy/failure checks passed.
- Exact-SHA GitLab mirror: [50769984815](https://github.com/ashubagri/Varta/actions/runs/50769984815) — success.
- Independent reviewer still outstanding; [issue #128](https://github.com/ashubagri/Varta/issues/128) is open with no reviewer response.
