# VARTA Assessment Remediation Plan

**Date:** 2026-12-24  
**Purpose:** Convert the latest repository assessment into a bounded, auditable remediation sequence.  
**Production baseline:** `main` at `28dd4cfd42024044f71437b6bbca292653bd181e`.  
**Status:** Planning document only; no production code, register data, runtime, dependency, model, or public Finder behaviour changed.

## Executive decision

VARTA should prioritize evidence quality, security controls, and reproducibility over adding technologies. The Eight-Source Programme remains in progress. The Individual Wealth Finder remains a separate acceptance track and must not be declared accepted based on research-branch CI.

No merge, production deployment, model/dependency adoption, investor-data processing, or external-service integration is authorized by this plan.

## Verified repository facts at checkpoint

- `main` is the production source of truth at the baseline SHA above.
- PR #131 (`research/varta-open-source-foundations`) is open, Draft, and unmerged. Its current head at the checkpoint is `2a2e40bcf1c8f7ab39dfaa8fb96d4b486596320b`; it is 244 commits ahead of main and changes 46 files. This is a broad diff, not a narrow research-only patch.
- Six GitHub workflow runs completed successfully for that PR #131 head: site checks, research static checks, isolated PDF worker sandbox, dependency advisory scan, GitLab mirror, and PR gate. These are research-branch checks, not production acceptance.
- PR #132 remains open, Draft, and unmerged at `6d431efe95dfe0d6864aeed6a27df46587dec736`. Its site-check workflow failed. Preserve the explicit limitation that the archive is not complete nationwide coverage.
- Main branch protection is not verified. The branch endpoint reported `protected: false`; an earlier protection endpoint was inaccessible. Do not claim required checks or enforced review protections are active.
- The research audit reported 39/39 register files and 2,465 rows, zero schema errors, 38 structural passes, and one optional-field data-quality review flag. The URL audit reported 404 rows without URL values in URL-bearing registers and one event-reference field requiring semantic review. These are audit findings, not proof that the underlying publisher evidence is complete or authoritative.

## Priority remediation backlog

### P0 — Protect production and establish trustworthy change control

1. Keep `main` unchanged until a narrowly scoped, exact-SHA reviewed change is ready.
2. Verify repository rulesets/branch protection through an authorized administrative path. Require pull requests, appropriate approvals, and passing required checks before production merges. Until verified, record the control as **not established**.
3. Separate the research-toolkit diff from Finder acceptance-test repairs and from production register/UI changes. Do not merge the 244-commit PR as a single unreviewed unit.
4. Require exact base/head SHA, changed-file inventory, reproducible test evidence, rollback instructions, and explicit release approval for every production-bound PR.
5. Keep private investor data, credentials, API keys, and personal identifiers out of source, tests, logs, CI artifacts, and public fixtures.

**Exit evidence:** verified repository protection configuration; small independently reviewable PRs; exact-SHA checks; documented rollback and backup-restore evidence.

### P1 — Close register provenance and data-quality gaps

1. Review all 404 rows lacking URL values in URL-bearing registers. For each row, classify the reason: official source URL available, source inaccessible, source not yet located, or not applicable. Never infer a filing or evidence source from absence.
2. Resolve the HLE-0061 missing optional `last_reviewed` value through source review or explicitly preserve it as unknown with a documented exception.
3. Resolve VFS-0116 URL/event-field semantics and decide whether it is a URL list, event reference, or another typed field. Preserve source rows and avoid lossy normalization.
4. Review the event-reference URL requiring semantic review.
5. Verify publisher authority, retrieval date, source date, exact URL, issuer identity, and row-level provenance for every register under review.
6. Approve register-specific freshness and normalization policies. A structural pass is not equivalent to source verification.

**Exit evidence:** signed-off row-level gap register, source links and retrieval metadata, explicit unknown/unavailable classifications, reproducible 39-register audit with no unexplained structural or semantic flags.

### P2 — Finish the scientific/financial research workstream safely

1. Produce one reviewed, reproducible report using only user-supplied or properly licensed financial data.
2. Use daily `VAvg`/WAP for all daily moving-average calculations. Never substitute daily closing prices when WAP is missing.
3. Reject or clearly flag missing WAP inputs; preserve units, dates, source provenance, and calculation definitions.
4. Do not add a market-data fetcher, valuation engine, or external data integration in this remediation phase.

**Exit evidence:** input provenance, reproducible calculations, tests for missing/invalid WAP, independent calculation review, and a report that clearly states limitations.

### P3 — Expand AI, OCR, multilingual and privacy evaluations

1. Expand synthetic Hindi and Marwari cases for document classification, OCR, abstention, false positives, false negatives, and confidence calibration.
2. Keep OCR and AI outputs as candidate evidence only; never treat extracted text or model classifications as proof of identity, ownership, or entitlement.
3. Evaluate Marwari language coverage independently. Do not label Marathi support (`mar`) as Marwari support.
4. Before any model or dataset adoption, verify exact upstream identity, release/commit provenance, code licence, model-weight terms, dataset rights, maintenance, advisories, transitive dependencies, telemetry, retention, training use, egress, and rollback.
5. Keep model execution disabled until the threat model and isolation tests pass. No production investor documents or live personal data in evaluation.
6. Expand privacy redaction tests across multilingual OCR errors, exact-span detection, false positives and false negatives. Synthetic redaction is not a claim of DLP capability.

**Exit evidence:** reviewed synthetic corpus and metrics, documented abstention policy, exact licence/data-rights review, isolated execution evidence, privacy limitations and rollback plan.

### P4 — Close document isolation, orchestration and operational security

1. Verify production upload isolation separately from the CI PDF-worker sandbox.
2. Test adversarial/scanned PDFs, decompression/resource exhaustion, malformed inputs, timeout handling, cleanup, and recovery.
3. Complete evidence-manifest integrity tests, including recovery and externally anchored/signed chain-head design before making tamper-evidence claims beyond the local chain.
4. Add tool-side authorization and data-access tests; typed argument validation alone is insufficient.
5. Review agent SDK dependencies, tracing, telemetry, retention, training use, and network egress before considering a runtime.
6. Exercise backup restoration and rollback. Record who can access data and where temporary files/artifacts persist.

**Exit evidence:** production-equivalent isolation test, adversarial corpus results, recovery drill, authorization tests, egress/retention decision, backup restore and rollback record.

## Separate Individual Wealth Finder acceptance track

Do not mark the Finder accepted until all of the following are evidenced against the exact deployed `main` SHA:

- Successful deployment of the exact intended main commit and live browser verification.
- All 39 public registers checked for row counts, freshness, publisher provenance, and source accessibility.
- Historical issuer and successor-security relationships reconciled to primary evidence; unresolved lineage remains visibly unknown.
- The 14-scenario desktop/mobile UI matrix passes, including privacy, false-positive, accessibility, and failure-state behaviour.
- Explicit non-entitlement language and the statement that the archive is not complete nationwide coverage remain visible.
- Hindi and Marwari guidance is reviewed for correctness and language distinction.
- Final source-link/freshness audit, user acceptance, and a published acceptance report are complete.

Independent human review remains deferred at the user's prior direction; do not arrange it or represent it as complete.

## Release gates and stop conditions

Stop and return to review if any of the following occurs:
- A source identity, publisher, licence, data right, or security property cannot be verified.
- A test requires real investor personal data or secrets.
- A proposed change weakens privacy, abstention, non-entitlement, or nationwide-coverage disclaimers.
- A change mixes research utilities, Finder acceptance repair, and production data/UI without a clear isolated scope.
- Exact-head tests are unavailable, stale, or do not match the proposed commit.
- Rollback or recovery cannot be demonstrated.

## Next bounded work batch

1. Produce a row-level register provenance gap report for the 404 missing-URL rows and the HLE-0061/VFS-0116 exceptions, using only primary public evidence and preserving unknowns.
2. Produce the licensed/user-supplied-data scientific report with WAP-only moving averages.
3. Add synthetic Hindi/Marwari adversarial and privacy evaluation cases.
4. Re-fetch main, both PRs, changed files, and exact-head workflow runs before each batch.
5. Update this plan and a laptop-ready handoff with exact SHAs, test evidence, blockers, and next steps after each completed batch.

**Current status:** remediation plan established; no remediation item is marked complete by this document.
