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

- Total issuer/form rows: **140**
- Rows with an issuer-specific original IEPF-2/IEPF-4 filing captured and verified in this register: **0**
- All 140 currently state that the original issuer-specific filing is not verified/captured.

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
5. **IEPF:** continue the 140 issuer/form checks only after identity gates; distinguish original filings from issuer disclosures and inaccessible portal data.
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


## 11. 23:06 IST Case Intelligence execution checkpoint — 19 December 2026

**Verified main before this batch:** `fae896a75d7ecffc9099e71dc41ca074f208f88a`  
**PR #110:** merged; exact merge commit `fae896a75d7ecffc9099e71dc41ca074f208f88a`. Its VARTA site-check run **50512100671** passed.  
**PR #108:** merged hardened dossier renderer; its site-check run **50505779224** passed.  

### New synthetic acceptance tests — PR #111
- Branch: `test/synthetic-case-a-b-acceptance-20261219`.
- Head: `8c1949bab224d7cebe8df57823ad09016eb0dfbd`.
- Files: `tools/test_case_pilot_acceptance.py` (121 lines) and `tools/case_dossier.py` (one-line status allowlist correction).
- Three tests cover Case A registrar objection/missing dividend acknowledgement/calculated versus confirmed allotment; Case B three separate leads with one unidentified; and duplicate lead ID rejection.
- The renderer status allowlist was corrected to preserve `issuer_confirmed` and `depository_confirmed` rather than silently displaying them as `not_verified`.
- PR #111 is one branch with three commits, ahead of main by 3 and behind by 0. Latest site-check run **50518355811** was in progress at last inspection. Do not merge until it completes successfully and the tests are confirmed by the CI job.

### New IEPFA Portal 2.0 status research — PR #112
- Branch: `research/iepfa-portal-2-status-20261219`.
- Head: `92b8a1f90b23507e741e74466db09ccc9342981a`.
- New file: `data/forgotten-shareholders/research/iepfa-portal-2-0-status-2026-12-19.md` (36 lines).
- PIB release dated 7-Aug-2026 described Portal 2.0 features and a November 2026 target; Business Standard report dated 17-Nov-2026 quoted IEPFA CEO's likely rollout by March 2027. Keep the existing MCA V3/integrated portal as operational baseline until official launch and live features are verified.
- Sources: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2296238&lang=1&reg=48 ; https://www.business-standard.com/industry/news/iepfa-to-upgrade-investor-claims-portal-targets-200-crore-in-disbursals-126111701349_1.html ; current MCA FAQ https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html . Retrieval date 19-Dec-2026. PIB roadmap status = verified as published; March 2027 target = partial/reported, not an official launch confirmation.
- PR #112 was one commit ahead/zero behind and mergeable; no workflow run had appeared at last inspection.

### Latest public source finding
The 17-Nov-2026 report indicates Portal 2.0's likely rollout moved to March 2027, after the earlier November target. Do not tell claimants that Portal 2.0 is already live. The current MCA FAQ still lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4 and IEPF-5 purposes. Keep investor-level restricted datasets out of public VARTA.

### Next actions
1. Wait for PR #111 run **50518355811**, verify its Python tests and merge only if successful.
2. Validate PR #112 and merge after successful site checks.
3. Rebase/recreate any further work from latest main; close or supersede stale duplicate handoff branches #106/#109 and the obsolete pre-hardening generator PR #105 after confirming they are no longer needed.
4. Implement evidence-led issuer identity graph edges and corporate-action reconciliation with primary-source requirements; then connect the evidence ledger to dossier output.
5. Keep actual private storage, OCR, authentication and access controls out of production until the security gates are implemented and independently reviewed.

**Case B:** ₹17,019 remains unidentified; no issuer match is claimed. Preserve all amount leads separately. No personal client records have been committed.
