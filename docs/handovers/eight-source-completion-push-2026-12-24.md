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
