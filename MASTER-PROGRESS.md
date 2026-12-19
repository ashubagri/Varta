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


## 12. Hourly Case Intelligence execution checkpoint — 19 December 2026, 21:05 IST

**Latest main SHA at start and before handoff edit:** `511d37876ba3f5b3e0548106f7b23b762289e3cc`  
**Merged this run:** PR #107, commit `511d37876ba3f5b3e0548106f7b23b762289e3cc`.  
**PR #107 site check:** run **50499579300**, completed successfully.

### Official source re-check
- Re-checked MCA Corporate Data Framework catalogue dated 20-Nov-2026: IEPF-2, IEPF-1 and IEPF-4 datasets are listed CAT-3 restricted. IEPF-4 description includes investor personal and holding data. This is a catalogue access classification, not an entitlement to access and not proof that all public issuer filings are unavailable.
- Re-checked MCA IEPF FAQ: IEPF-1, 1A, 2, 4 and 5 purposes remain distinct; investor-wise attachments are required for relevant V3 filings and validated against form figures.
- Re-checked MCA nodal-officer lookup disclaimer: results are based on latest company IEPF-2 submission and must be verified with the concerned company before legal reliance.
- Sources: https://www.mcacdm.nic.in/docs/Data_Framework_Datasets_ocr-20261120.pdf (p.1 rows 1–3); https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html; https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services/details-of-nodal-officer-and-deputy-nodal-officer.html. Retrieved 2026-12-19.

### Dossier renderer reconciliation
- Previous PR #105 remains open but diverged (2 ahead / 1 behind) and must not be merged. Its original 5-test PR site-check **50493415477** passed against an older base only.
- Recreated renderer and tests in PR #108 from latest main `511d37876ba3f5b3e0548106f7b23b762289e3cc`: `tools/case_dossier.py` (140 lines) and `tools/test_case_dossier.py` (83 lines), two commits, head `ead02c00e47abeec316adcba037a90e4f1b0658e`.
- Security change: no arbitrary free-text fields are rendered. Only bounded tokens, enumerated statuses and numeric quantities are allowed; private names, folios, vault refs, OCR and objection narratives are omitted. Six synthetic tests cover human approval, unidentified leads, calculated-only entitlements, invalid privacy class, private/free-text omission and token injection.
- PR #108 is 2 ahead / 0 behind and mergeable. Its site-check run **50505779224** was queued at this checkpoint. Do not merge until it completes successfully and code/test integration is reviewed.

### PRs and workflow state
- PR #107 merged; PR #108 open and queued.
- PR #105 old renderer branch: do not merge; retain only for comparison until PR #108 validated, then close as superseded.
- PR #106 old handoff branch is 1 ahead / 1 behind (diverged); do not merge. This checkpoint supersedes its stale handoff.
- PR #98, #90, #89, #83, #81, #80, #79, #78, #77, #76, #40, #41 remain open; reconcile individually against main before merge.
- Main push workflow listing at checkpoint returned GitLab mirror run **50499546278** success; no other push runs were returned in that query. Re-check after subsequent merge.

### Next actions
1. Wait for PR #108 run **50505779224**; inspect full CI result and merge only if green.
2. Add synthetic Case A registrar ledger reconciliation and Case B three-independent-lead tests; never guess the ₹17,019 issuer.
3. Integrate dossier generation with the validated case schema/evidence ledger and retain page/row provenance privately.
4. Continue issuer-level public research only from lawful, public primary sources; do not scrape/index CAT-3 investor datasets.
5. Implement private storage only after authentication, encryption, access control, audit and retention are enforceable. No real uploads in public Git.

**Privacy:** no claimant identifiers, client correspondence, investor-wise IEPF rows, private source files or case-specific personal information are included in this checkpoint.
