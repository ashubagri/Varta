# VARTA Eight-Source Programme — verified completion-push handoff

Date: 2026-12-24
Purpose: exact-head evidence checkpoint; not a completion, merge or release approval.

## Re-fetched repository state

- Repository: `ashubagri/Varta`; public; default branch `main`.
- Production baseline: `main` SHA `28dd4cfd42024044f71437b6bbca292653bd181e`.
- PR #131: open, Draft, unmerged; base SHA `28dd4cfd42024044f71437b6bbca292653bd181e`; research branch `research/varta-open-source-foundations`.
- PR #131 code head whose tests were verified: `c9069ed30ba14ff6191e0f1e7cbf9d89513d8bf1`.
- Programme matrix update commit: `30b7b07546e432bde4017a46991725ccc175a755`; resulting matrix blob SHA `da71f42f0e3ef19375795dd25299209dd4f68881`.
- After that documentation-only commit, PR #131 head is `30b7b07546e432bde4017a46991725ccc175a755`. No workflow runs were returned for this documentation-only head. The code tested at `c9069ed...` was not changed by the matrix update.
- PR #132: open, Draft, unmerged; head `6d431efe95dfe0d6864aeed6a27df46587dec736`; separate Finder test-baseline repair.
- PR #131 compares to main as 228 commits ahead, 0 behind, with 46 changed files. This is a substantial diff and must not be treated as merge-ready merely because selected CI checks pass.

## Exact-SHA checks on PR #131 code head c9069ed...

| Workflow | Run ID | Result |
|---|---:|---|
| Site checks | 51509750483 | success |
| Research static checks | 51509750546 | success |
| Isolated PDF worker sandbox | 51509750604 | success |
| Dependency advisory scan | 51509750471 | success |

Detailed evidence:
- Research static job ran package compilation, the standard-library safety test suite and the 39-register offline audit. Audit: 39/39 files found; 2,465 rows; zero schema errors; 38 structural passes; one data-quality review flag for a missing optional trailing `last_reviewed` value. URL audit: 2,619 HTTPS references; zero invalid or non-HTTPS references; 404 rows missing URL metadata in URL-bearing registers; one URL in an event-reference field requiring semantic review.
- Dependency-backed test job installed only the five exact hash-locked wheels into an isolated CPython 3.14.4/Linux x86-64 environment; `pip check` was clean and dependency-backed tests passed.
- PDF sandbox job passed all 12 PDF extraction/worker tests in a networkless, read-only, non-root, resource-limited container.
- OSV scanner checked the five locked packages and reported no issues.
- Site/browser job passed 87 responsive checks across 29 pages and 3 widths, nine recovery-journey smoke checks, and Finder privacy/failure-state browser checks.

These are exact-head automated checks, not proof of source authority, complete lineage, independent security assurance, production upload isolation or final Finder acceptance.

## Known failing checks outside the current PR #131 code head

1. Main site run `51345599845` on main SHA `28dd4c...` failed during the combined compile/unit-test step. Its log shows 179 tests and nine assertion failures. Examples include stale expected counts (12 versus 14 successor events; 120 versus 139 security-history rows; expected aggregate 2,838 versus observed 2,706), plus security-history/provenance assertions. Later site/browser stages were skipped. The current PR #131 exact-head site workflow passed; do not conflate these two SHAs.
2. PR #132 site run `51381148435` failed one of 179 tests because the page did not contain the required explicit statement that the archive is not complete national coverage. Do not weaken or remove that limitation. PR #132 remains unmerged; PR #131's site/browser run passed with its page wording update.

## Operational and security gates

- Branch-protection endpoint returned 403 `Resource not accessible by integration`; branch protection is therefore unverified. The rulesets endpoint returned an empty list. Do not report branch protection as verified.
- No merge, production deployment, main-branch change, new external runtime/model adoption, private investor data use or credentials/secrets use occurred.
- PR #131 and PR #132 remain Draft and unmerged. Do not merge either without explicit user approval.
- No Investor Recovery Workspace until all eight workstream exit criteria pass.
- Independent human review remains deferred at the user's request; do not ask or arrange it.

## Remaining exit criteria

1. **Python/Pandas:** source-date and publisher verification; resolve VFS-0116 semantics and HLE-0061 optional field; review 404 missing URL metadata rows; approve register-specific freshness and normalization policies.
2. **Scientific research:** complete a reviewed report using licensed/user-supplied data only; daily moving averages must use daily `VAvg`/WAP only, never closing prices.
3. **AI evaluation:** expand reviewed synthetic Hindi/Marwari/adversarial cases and report false positives, false negatives and abstention. No model adoption before exact model/data licence and security review.
4. **Document research:** production upload isolation, adversarial/scanned-page corpus, signed or externally anchored evidence-chain head and recovery tests.
5. **Agent/evaluation:** tool-side authorization/data-access tests; SDK dependency, tracing, retention and egress review before runtime adoption.
6. **OCR/models:** exact Tesseract/traineddata release and terms; real CER/WER evaluation in an isolated environment; lawful Marwari support assessment; separate Gemma weight terms. `mar` is Marathi, not Marwari.
7. **Conversion/privacy:** expanded multilingual/OCR redaction evaluation, transitive dependency/licence/advisory review and sandboxed conversion tests. Current synthetic redaction is not DLP.
8. **Architecture:** current maintenance/advisory checks, threat-model validation, backup restoration and rollback exercise.

## Next actions

- Use primary, source-dated public evidence to resolve missing source/provenance fields; preserve unknowns and never infer non-filing.
- Complete the Workstream 2 report and expanded synthetic evaluation without introducing unreviewed dependencies.
- Close operational security evidence for upload isolation, tool authorization, telemetry/retention, rollback and backup restore.
- Re-fetch exact main/PR SHAs and workflows before every further edit. Attach evidence to exact commits and keep the programme matrix current.
- Do not mark a workstream complete until its exit evidence is reproducible. All eight remain in progress; Finder acceptance remains a separate later phase.


## Latest workflow revalidation — 2026-12-24

- At the start of this run, PR #131 was open/Draft/unmerged at `9c276fa655876b0c3697926bf13f75650f5b46f5`; main remained `28dd4cfd42024044f71437b6bbca292653bd181e`. PR #132 remained open/Draft/unmerged at `6d431efe95dfe0d6864aeed6a27df46587dec736`.
- Workflow lookup keyed to PR #131 head returned four successes: site checks `51512513582`, research static checks `51512513573`, isolated PDF worker `51512513539`, OSV dependency scan `51512513616`.
- Logs show the Actions runner tested synthetic PR merge ref `a6360fdeaf64226814672a8d672d07a503866e45` (head merged with main), not a production deployment.
- Research tests: 76 standard-library + 33 dependency-backed passed. Offline audit: 39/39 registers, 2,465 rows, zero schema errors, 38 structural passes, one optional-field review flag, 2,619 HTTPS references, 404 rows missing URL metadata, zero invalid/non-HTTPS URLs, one URL in event-reference field requiring semantic review.
- Site: 179 unit tests passed; 87 responsive checks across 29 pages/3 widths; nine recovery journeys; Finder privacy/failure-state browser checks across five widths all passed. OGD live check logged two bounded network retries/timeouts; the suite completed successfully.
- PDF worker: 12 tests passed in restricted networkless container. OSV: five exact locked packages scanned; no issues found.
- These results do not establish source authority, complete national coverage, legal identity, ownership, entitlement, independent security review, or production readiness. The 404 metadata gaps and one optional-field issue remain unresolved pending source evidence/human review. VFS-0116 semantic mapping and publisher/freshness verification remain open.
- No code/data change, new dependency/model/runtime adoption, investor data or credentials were involved in this evidence refresh. No merge/deployment occurred. All eight workstreams remain incomplete; Finder acceptance and Investor Recovery Workspace remain gated. Independent human review remains deferred at the user's request.


## Latest run — exact-head checks completed (2026-12-24 11:07 IST)

- Fresh repository and PR reads confirm production main/base SHA `28dd4cfd42024044f71437b6bbca292653bd181e`; PR #131 is open/Draft/unmerged at `a7e43220e80e64b237f0bcf97deee5d8e97a74ef`; PR #132 is open/Draft/unmerged at `6d431efe95dfe0d6864aeed6a27df46587dec736`.
- Exact-head PR #131 workflows all completed successfully: site `51513497551`, research static `51513497661`, PDF sandbox `51513497606`, OSV `51513497585`.
- Verified job logs: 33 dependency-backed tests passed; the standard-library suite and 39-register audit completed with 39/39 files, 2,465 rows, zero schema errors, 38 structural passes, one optional-field review flag, 2,619 HTTPS references, 404 missing URL metadata rows, zero invalid/non-HTTPS URL references and one URL in an event-reference field flagged for semantic review. Site checks passed 87 responsive checks (29 pages × 3 widths), nine recovery journeys and Finder privacy/failure-state checks. PDF sandbox passed 12 tests. OSV scanned five exact locked packages and found no issues.
- Latest classifier evaluation hardening on this PR head is therefore CI-verified; no model/dependency/runtime adoption. The programme matrix has been updated in this run; the handoff update follows in a separate documentation commit.
- Current blockers remain the same: HLE-0061 optional field, VFS-0116 semantic mapping, 404 missing URL metadata rows and publisher/freshness validation; reviewed Workstream 2 report; broader synthetic Hindi/Marwari/adversarial AI/OCR evaluation; stronger production upload isolation and signed/anchored evidence chain; tool-side authorization and SDK retention/egress review; real OCR/model-term validation; broader redaction/conversion assessment; and backup restore/rollback proof.
- Main workflow `51345599845` remains failed on main SHA `28dd4c...`; PR #132 remains separate. Branch protection remains unverified (prior API 403); do not claim otherwise.
- No merge, production deployment, main modification, investor data or secrets. All eight workstreams remain partial. Do not begin Investor Recovery Workspace. Independent human review remains deferred as requested.
- Next: continue with source-dated public evidence review for Workstream 1 and/or a synthetic-only Workstream 2/3 slice; re-fetch all refs and exact-head workflows before edits.


## 2026-12-24 cross-chat, device and automation reconciliation

- This checkpoint consolidates available prior-chat context, current GitHub repository state and the saved hourly automation record. GitHub remains the cross-chat/laptop/mobile shared source of truth; local uncommitted laptop files and every open device chat cannot be inspected automatically. Before resuming, compare local `git status` and branch against the exact SHAs below; never overwrite local changes.
- Production `main` is unchanged at `28dd4cfd42024044f71437b6bbca292653bd181e`.
- PR #131 remains open/Draft/unmerged on `research/varta-open-source-foundations`, base `28dd4cfd42024044f71437b6bbca292653bd181e`, current pre-handoff documentation head `7f3de2d8f731d51660ac0731e99fc0169486b278`. Four exact-head PR workflows all passed: site checks `51519354956`; research static checks `51519354976`; PDF worker sandbox `51519354848`; OSV dependency scan `51519354890`. Their jobs all completed successfully. This confirms the 7f3de2d documentation revision's PR validation; it does not make the PR merge-ready or establish all programme exit criteria.
- PR #132 remains open/Draft/unmerged at `6d431efe95dfe0d6864aeed6a27df46587dec736`; its last known site check `51381148435` failed the explicit no-complete-national-coverage wording assertion. Do not remove that limitation.
- Main workflow history was reconciled: main site checks `51345599845` on main SHA `28dd4c...` failed 9 of 179 tests, including stale expected counts (12 vs 14 successor events; 120 vs 139 security-history records; aggregate 2,838 vs 2,706) and a provenance assertion for VFS-0009. Do not conflate this main failure with passing PR #131 checks.
- Separate main live Finder workflow `51345599801` completed successfully. Its log confirms a successful Pages deploy job for the exact main SHA and a synthetic live-browser check: Forgotten Shareholders-to-Finder click-through, 390px mobile and 1366px desktop layouts, official links, Hindi/Marwari, synthetic clue privacy, no URL/storage/cookie/network leakage, and clear/reset. This is useful partial live evidence only; it does not satisfy the full 14-scenario acceptance matrix, 39-register source/provenance audit, complete primary lineage, independent security/privacy/accessibility review, or explicit user acceptance. It is a historical workflow result, not a new deployment action in this reconciliation.
- Latest saved automation `Automation_c24e72cd1b3881918ced9c8a7274ba00` is enabled and active, hourly at minute 05 Asia/Kolkata, using existing-chat thread mode. Latest recorded run completed at `2026-12-24T05:38:10Z` (11:08 IST); next run is `2026-12-24T12:05:00+05:30`. Recent run history shows repeated completed hourly runs. Automation output is reconciled with this handoff; future results must be fetched, not assumed.
- Current programme evidence remains: 39/39 register files structurally found; 2,465 rows; zero schema errors; 38 structural passes and one optional-field review flag; 2,619 HTTPS references; 404 missing URL metadata rows; one URL in an event-reference field flagged for semantic review. Five exact hash-locked research dependencies scanned by OSV with no issues. PDF worker passed 12 restricted-container tests. These checks do not prove source authority, publisher freshness, ownership, entitlement or national completeness.
- All eight workstreams remain partial. Outstanding: HLE-0061 optional field; VFS-0116 semantic mapping; 404 URL metadata gaps and publisher/freshness verification; reviewed Workstream 2 report using licensed/user-supplied data and daily VAvg/WAP-only moving averages; reviewed synthetic Hindi/Marwari/adversarial AI/OCR/redaction evaluation; production upload isolation and evidence-chain recovery; tool-side authorization and SDK retention/egress assessment; exact OCR/model terms and CER/WER evaluation; dependency/privacy review; backup restoration and rollback evidence.
- Branch protection remains unverified (prior API 403). Independent human review remains deferred at the user's request. No new external technology was adopted and no new deployment was initiated in this reconciliation. Do not merge PR #131/#132 or begin Investor Recovery Workspace without the required gates and explicit approval.
- Laptop resume protocol: fetch and inspect before switching branches; preserve local changes; use `git status --short --branch`; fetch origin; compare against PR #131 head `7f3de2d8f731d51660ac0731e99fc0169486b278` (then refresh again because this handoff update creates a newer documentation commit); never push laptop edits blindly. After the handoff commit, update the exact head SHA and rerun status verification.


## 2026-12-24 12:06 IST — scheduled run exact-head refresh

- Fresh public search for the VARTA project name returned several unrelated projects/products using the same name; none was adopted or treated as authoritative for this repository. No external package/model/API/dataset was installed, cloned, imported, connected or integrated. Search references were not used as project dependencies.
- Re-fetched repository state: `main` remains `28dd4cfd42024044f71437b6bbca292653bd181e`. PR #131 remains open, Draft and unmerged; current head before this note was `5e371251c5c34d45f76803b4a33cfa50272cd275`, base is the unchanged main SHA. PR #132 remains open, Draft and unmerged at `6d431efe95dfe0d6864aeed6a27df46587dec736`.
- Exact PR #131 head `5e371251c5c34d45f76803b4a33cfa50272cd275` now has four completed successful workflows: site `51525559788`; research static `51525559904`; isolated PDF worker `51525559694`; OSV dependency scan `51525559740`. Site: 179 tests passed; 87 responsive checks across 29 pages × 3 widths; nine recovery journeys; Finder browser/privacy checks across five widths passed. Research: 78 standard-library tests and 33 dependency-backed tests passed. Offline audit: 39/39 register files, 2,465 rows, zero schema errors, 38 structural passes, one optional-field review flag, 2,619 HTTPS references, 404 rows missing URL metadata, zero invalid/non-HTTPS references, one URL in an event-reference field requiring semantic review. PDF worker: 12 tests passed. OSV: five exact locked packages, no issues reported.
- PR #132's latest known site workflow `51381148435` remains failed. No changes to PR #132.
- Main history remains distinct: site workflow `51345599845` failed 9/179 assertions on main SHA `28dd4c...`. Separate live Finder workflow `51345599801` did pass its exact-main Pages deploy job and limited synthetic live-browser check (390px mobile, 1366px desktop, click-through, Hindi/Marwari, synthetic clue privacy, no URL/storage/cookie/network leakage, clear/reset). This does not satisfy the complete 14-scenario UI matrix, primary-source lineage, complete provenance/freshness, independent security/privacy/accessibility/false-positive review, exact-main green CI, or user acceptance. It is historical evidence; no deployment was initiated in this run.
- Security decision for this increment: documentation/evidence-only update. No code or external component was changed because this run has no isolated repository checkout/test runner to validate a safe code patch; do not claim a new implementation slice. Existing verified classifier evaluation hardening remains in PR #131. This is a deliberate fail-closed deferral, not programme completion.
- No investor data, secrets, API keys or private clues used. No scraping, claims, emails, registrar contact, CAPTCHA/login bypass, unlicensed market data, merge or production deployment. Branch protection remains unverified (prior API 403). Independent human review remains deferred at user's request.
- All eight workstreams remain partial. Priority blockers: HLE-0061 optional field, VFS-0116 semantic mapping, 404 missing URL metadata and publisher/freshness evidence; Workstream 2 reviewed analysis on licensed/user-supplied data using daily VAvg/WAP only for moving averages; expanded reviewed synthetic Hindi/Marwari/adversarial AI/OCR/redaction evaluations; upload isolation and evidence-chain recovery; tool authorization and agent SDK retention/egress assessment; exact OCR/model terms and CER/WER evaluation; conversion/privacy supply-chain review; backup restore and rollback proof. No Investor Recovery Workspace until all eight exit criteria pass. Finder gates remain closed pending the later acceptance sequence and explicit user acceptance.
- Next run: re-fetch main, both PRs, programme/handoff files and exact-head workflows; continue only with a bounded synthetic-only test or source-evidence/provenance review. Preserve unknowns; do not infer missing filings or national completeness.


## Scheduled checkpoint — 2026-12-24 13:05 IST

### Fresh repository and exact-SHA verification
- Re-fetched repository metadata: `main` is the default branch. Current main README blob SHA: `a2ecb93982d89e885e6028c9d3b165da0bf86b1a`. No main-branch write was made.
- PR #131: open, Draft, unmerged; base/main SHA `28dd4cfd42024044f71437b6bbca292653bd181e`; head `a7f34763d000badd1fa2b028c6021f65a04a317a` before this checkpoint documentation update.
- PR #132: open, Draft, unmerged; same base SHA; head `6d431efe95dfe0d6864aeed6a27df46587dec736`.
- Recent commit lookup confirms main's latest returned commit remains `28dd4cfd42024044f71437b6bbca292653bd181e`; no intervening main commit appeared in the returned history.
- Four exact-head PR #131 workflows completed successfully for `a7f34763...`: site `51528184166`; research static checks `51528184135`; restricted PDF worker `51528184039`; OSV scan `51528184122`. Their constituent jobs all report completed/success. This is research-branch validation only, not main CI, merge approval or production acceptance.
- PR #132 latest returned workflow remains failed `51381148435`; preserve explicit statement that the archive is not complete nationwide coverage.

### Public-source discovery and adoption decision (Workstream 6)
- Current public search for “VARTA” returned several unrelated same-name projects and a separate Indic-language Varta corpus/model family. Name similarity is not proof of relationship to the VARTA repository or suitability for adoption.
- The surfaced Varta-BERT model card identifies Apache-2.0 for that model and describes English plus 14 Indic languages; its listed languages do not include Marwari. Varta-T5's surfaced model page describes the same language family, but the returned result did not establish complete dataset rights, all upstream corpus permissions, current maintenance/security posture, or the exact model card licence. The related Varta corpus contains third-party news articles, so model licence alone would not establish dataset reuse rights.
- Decision: candidate-only research note; do not download, clone, execute, import, connect or integrate the model/dataset. Marwari capability is unproven; no language-quality claims. Defer until repository ownership/authenticity, commit/release provenance, model weights and tokenizer terms, training-data rights, maintenance/advisories, transitive dependencies, execution isolation, telemetry/egress, prompt/tool abuse, PII retention/training, signatures and rollback are independently documented and mitigations verified. No residual risk accepted.
- Other search results included an unrelated Android scam-assistant project and a same-name daemon-health project. They are unrelated to VARTA Awakening; no adoption or contact was initiated.

### Security and implementation decision
- This run made no code/dependency/model/data adoption. No isolated checkout/test runner was available through the connected GitHub actions, so a new executable slice could not be safely authored and tested in this run. Fail closed; no claim of a new implementation slice.
- No investor data, secrets, API keys, private clues, scraping, claims, emails, registrar contact, CAPTCHA/login bypass or unlicensed market data were used. No merge or production deployment. Branch protection remains unverified. Independent human review remains deferred.
- Existing evidence remains: 39/39 register files, 2,465 rows, zero schema errors, 38 structural passes and one optional-field review flag; 2,619 HTTPS references, 404 rows missing URL metadata, and one URL in an event-reference field requiring semantic review. These are structural checks, not proof of issuer authority, freshness, ownership or completeness.
- All eight workstreams remain partial. Next priority: close source evidence/metadata gaps and produce a synthetic/licensed-data Workstream 2 report with daily moving averages exclusively from daily VAvg/WAP; expand synthetic Hindi/Marwari evaluation; continue upload isolation, tool authorization, exact licence and recovery/rollback evidence. Do not start Investor Recovery Workspace. Finder acceptance remains gated; no nationwide completeness claim.
