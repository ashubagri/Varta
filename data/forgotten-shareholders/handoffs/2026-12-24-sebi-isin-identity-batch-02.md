# Laptop handoff — SEBI identity and annual-report retrieval batches 02–03

Date: 2026-12-24  
Repository: https://github.com/ashubagri/Varta  
Base branch: `main`  
Base SHA: `28dd4cfd42024044f71437b6bbca292653bd181e`  
Working branch: `research/sebi-isin-identity-batch-2026-12-24`  
Draft PR: https://github.com/ashubagri/Varta/pull/135

## Exact commits

- `ab4800b669151a31fec1d30a0f45ee924b304a78` — four SEBI ISIN directory observations in the RTA directory.
- `7da69c1d53f56f2c5da3082e4b5c4f9bb88a971b` — batch-02 SEBI ISIN audit note.
- `68ff7178a71962d57d7873c8c6fedf93d2f65fdf` — original handoff.
- `5f3a8daeb9edb69965984ac9157bca1504770aeb` — verified VFS-0018 current issuer/RTA details.
- `cdf3fe4f4993701c0cc359f942d4539cb05fabed` — two VFS-0018 annual-report rows updated.
- `c202af50154ff3ad40680b363ce2a695502d60df` — batch-03 lineage and annual-report retrieval note.
- `67257b8960553c41413ebbf76bf63e0d7e09c760` — handoff refreshed with batches 02–03.
- `38110a9c1070de74e134ca278f67f01e8fe4944a` — restored explicit “historical notice-name only” provenance wording on four SEBI ISIN observations, preserving the Finder's fail-closed identity label.
- This file is being refreshed after the latest commit; fetch branch head again before relying on exact-head CI.

## Work completed

### Four SEBI ISIN observations

- VFS-0006 AMIGO EXPORTS — INE531101017, SEBI directory ACTIVE.
- VFS-0007 ANKUSH FINSTOCK — INE403101012, ACTIVE.
- VFS-0009 ARROW SECURITIES — INE409601015, ACTIVE.
- VFS-0010 AVR SECURITIES — INE430701016, ACTIVE.
- These are current SEBI ISIN-directory observations only. They do not establish CIN, current exchange listing/trading, uninterrupted historic security continuity, or RTA appointment. All four remain Pending for current RTA recipient.
- Their provenance strings retain “historical notice-name only” so the current ISIN evidence does not upgrade the historic-name identity classification.

### One issuer identity/RTA chain and two annual reports

- VFS-0018 historic Dhruv Makhan (India) Limited → Vaghani Techno-Build Limited → Emrock Corporation Limited.
- Current CIN: `L41001GJ1994PLC168513`; BSE scrip 531676.
- Current RTA named in issuer FY2025-26 annual report: Accurate Securities & Registry Private Limited, Ahmedabad address.
- FY2024-25 and FY2025-26 annual reports retrieved from issuer-hosted URLs; detailed review pending.
- RTA email/phone are sourced from FY2024-25 report and carry a re-confirm-before-dispatch caveat.
- FY2021-22 to FY2023-24 annual reports remain open. IEPF-2/IEPF-4 original filing receipts remain unverified.

## Current workqueue impact (recounted from branch CSV)

- Annual-report coverage: 352 rows; 334 rows still have no `document_url`; 329 rows still have annual-report status “Not yet checked”. Two VFS-0018 rows now contain FY2024-25 and FY2025-26 report URLs, but detailed review is pending.
- Issuer/RTA directory: 71 rows; 8 have an evidence-source URL; 3 are Verified; 1 is Conflict; 67 remain Pending. Four pending records have SEBI ISIN evidence only; VFS-0018 is the newly verified issuer/RTA chain.
- The two retrieved reports are not counted as fully reviewed annual reports. No IEPF filing-receipt gap is closed.

## Files changed in this PR

- `data/forgotten-shareholders/issuer-rta-contact-directory.csv`
- `data/forgotten-shareholders/issuer-year-coverage.csv`
- `data/forgotten-shareholders/research/register-audits/sebi-isin-identity-crosscheck-2026-12-24-batch-02.md`
- `data/forgotten-shareholders/research/register-audits/issuer-lineage-and-annual-report-retrieval-2026-12-24-batch-03.md`
- `data/forgotten-shareholders/handoffs/2026-12-24-sebi-isin-identity-batch-02.md`

## Validation and safety

- Both CSVs were re-fetched from the isolated branch before editing and rewritten with proper CSV quote escaping.
- Only the four named SEBI ISIN records and VFS-0018 in the RTA directory were intentionally modified.
- Only VFS-0018 FY2024-25 and FY2025-26 rows were intentionally modified in the annual-report coverage register.
- No IEPF receipt or investor-specific record was retrieved.
- No personal investor data, credentials, external package, model, or API integration was used.
- No main-branch write, merge, production code change, or deployment.
- A prior site-check run on head `67257b8960553c41413ebbf76bf63e0d7e09c760` failed. One failure was caused by our change to the four provenance labels; commit `38110a9c1070de74e134ca278f67f01e8fe4944a` restores the required historical notice-only wording. The remaining failures were unrelated existing register/test baseline mismatches: security-history row count (139 vs expected 120), company-name-successor row count (14 vs 12), total audited rows (2706 vs 2838), a blank Vesuvius `varta_id`, and the VFS-0038 historical liquidation wording. Exact-head re-run for `38110a9...` is pending; do not claim the site checks pass.

## Next steps

1. Re-fetch exact branch head and exact-head site-check results after commit `38110a9...`.
2. If any test still fails, separate regressions introduced by this PR from pre-existing register-count/schema failures; do not change unrelated registers without a focused audit.
3. Review the two retrieved annual reports substantively, especially IEPF/unclaimed dividend/suspense disclosures.
4. Obtain original issuer-specific IEPF-2/IEPF-4 receipts via authorised public/issuer routes.
5. Continue FY-specific report retrieval for remaining workqueue rows and current identity/RTA verification for remaining historical names.

## Release state

PR #135 is Draft and unmerged. No merge or deployment. Keep `main` unchanged without explicit approval.


## Eight-source programme update — 2026-12-24

- Added `docs/eight-source-technology-programme.md` (blob SHA `caffec76085939706cedc128bbbd0f218f5a8caf`) with the mandatory 15-part security gate, eight candidate workstreams, intended outcomes, exit criteria and Finder acceptance constraints.
- This is a documentation-only programme baseline. No new package, model, API, dataset, agent, workflow or service was installed, executed, imported, connected or integrated.
- PR #131 exact-head checks at `2a2e40bcf1c8f7ab39dfaa8fb96d4b486596320b` succeeded, but do not amount to a full item-specific security approval.
- PR #132, #133, #134 and #135 site-check workflows have failed on their recorded heads. PR #135 latest exact head is `ef4f3f0c30328ca6c2ba1da62525ca19dffe0e5e`; no workflow run was returned for that exact SHA at the final check. Earlier failure run 51546778069 was on head `38110a9c1070de74e134ca278f67f01e8fe4944a`.
- PR #135 remains Draft, unmerged; latest mergeable flag is false. Main remains `28dd4cfd42024044f71437b6bbca292653bd181e`.
- Programme blockers: complete item-specific security assessments for each candidate; inspect PR #131 code/lockfile/container details; resolve site-check failures; no new adoption until mitigation evidence and residual-risk acceptance are recorded.
- Investor Recovery Workspace remains blocked. Finder acceptance remains incomplete; independent human review remains deferred at the user's request.
