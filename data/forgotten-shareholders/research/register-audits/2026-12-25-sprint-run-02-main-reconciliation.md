# Forgotten Shareholders sprint — run 02 main reconciliation

**Checked:** 25 December 2026, 03:52 Asia/Kolkata  
**Main SHA:** ecf93a3dcf4dc1733fd12355a6365f7a4d3dd25d  
**Scope:** read-only reconciliation of current-main register values and open research PRs. No issuer status was changed.

## Current-main annual-report queue

Source: `data/forgotten-shareholders/issuer-year-coverage.csv`, blob SHA `4593f73418e000c334961692815704a641ca9d7a`.

A direct row parse gives 352 rows. Sixteen rows have an annual-report status beginning with `Reviewed`; 331 remain `Not yet checked`; five are `Restricted / login or paid access required`. The CSV contains 336 blank `document_url` values. These are raw field counts, not a claim that every blank is actionable: report applicability, restrictions and pending source work must be assessed row by row.

This differs from the 25-Dec VFS-0041 research note, which reports 27 reviewed, 317 not yet checked, 3 not applicable, and 325 raw blank URLs (322 actionable after excluding three post-dissolution periods). The current-main CSV parsed here does not reproduce those figures: its current statuses show 16 reviewed, 331 not yet checked, and five restricted rows, with no rows in a not-applicable annual-report status. Treat this as a material reconciliation gap. Do not copy the VFS-0041 note's totals into the CSV or describe the note's figures as current-main counts until the exact source commit/branch and row-level delta are reconciled.

## RTA and issuer evidence

Current-main `issuer-rta-evidence.csv` blob SHA: `909068cc566e47b17f9bb8ed9651ea99bf8fb681`. It contains historical issuer-report RTA evidence entries, which are not equivalent to current appointment verification. The issuer/RTA aggregate remains unresolved by this pass; the prior run's 6 verified / 63 pending / 1 conflict / 1 not applicable must be treated as a research-note assertion pending direct parse of the canonical status register.

The Frontline RTA discrepancy remains explicitly unresolved in PR #149. No contact or appointment inference is made.

## Open PR inventory

As checked at 03:52 IST, the open-PR API returned PRs #149 through #131 (plus older open PRs). The directly relevant current research PRs remain Draft:
- #149 Frontline RTA conflict evidence — head `7fb7b7ea946fc3f28c10ab49e256b83cae106d0b`
- #148 RR MetalMakers FY2025-26 report URL and RTA evidence — head `484df068e1ae584d3165c6a29c39a8bf5bb9c41b`
- #147 VFS-0027 FY2023-24 annual-report review — head `28b06f32cf6f31167d21bbf62c9fd3cdc1af5394`

PR #149 exact-head workflow run `51670589296` concluded failure. No merge or main write occurred. PR #147 is an existing PR; it is not newly created by this run.

## Primary-source research already present on main

Avoid duplicate work on these current-main research notes:
- VFS-0041 Naisargik Agritech: NCLT dissolution order dated 05-Jul-2023; FY2023-24 onward applicability assessed, while FY2021-22 and FY2022-23 remain unchecked. Official order: https://ibbi.gov.in/uploads/order/d5ca9fa2286a5e32a74d3b7928c21d56.pdf
- VFS-0049 Realtime Finlease: SEBI and MCA name/CIN corroboration; security mapping, ISIN, RTA and all five annual-report periods remain unresolved.
- VFS-0053 RR Metalmakers: FY2023-24 and FY2024-25 reports reviewed; FY2025-26 report PDF not retrieved; actual IEPF transfer/receipts and latest RTA appointment remain unverified.

## Corrections to prior sprint narration

The prior chat update's claim that the live main SHA was `b4d6d971c13e9400bd7996b468e3ef02316baf0d` is stale. The current main ref at this check is `ecf93a3dcf4dc1733fd12355a6365f7a4d3dd25d`. Its claim of a newly created PR #147 is also incorrect: PR #147 already exists in the live open-PR inventory. Do not use prior narrative figures of 17 reviewed / 330 unchecked / 335 blank as current-main counts.

## Next action

Reconcile the 16/331/336 CSV counts against the newer research PR branches and audit notes. Keep all rows unresolved where source evidence is incomplete. Parse the canonical issuer/RTA contact register directly before publishing aggregate status counts. Run exact-head CI for any data-changing PR and preserve Draft state.


## Run-02 exact follow-up — 25-Dec-2026 03:57 Asia/Kolkata

The canonical RTA directory was directly parsed from current main:
- File: `data/forgotten-shareholders/issuer-rta-contact-directory.csv`
- Blob SHA: `8def81bc50a8053e4917d1d830a87a2a487d9555`
- Rows: 71
- Verified: 2
- Pending: 68
- Conflict: 1
- Not applicable: 0

This is the directory's exact `verification_status` tally. It does not count the separate historical RTA-evidence ledger as current appointments. No RTA status changed.

The current-main issuer-year CSV was reparsed in full (not inferred from this note): 352 rows; status groups are 16 Reviewed, 331 Not yet checked, five Restricted / login or paid access required; raw blank `document_url` count 336 and populated count 16. The five restricted rows remain restricted, not marked not-filed. No row is marked Not applicable in this register. The previously cited VFS-0041 note figures (27/317/3/325) are not reproduced by this main snapshot and remain a branch/note reconciliation issue.

## Exact-head Actions recheck

- PR #142 head `473a9df1872ca394cf1ce1f73fb25b5f91132f3f`: site-check run 51672040178 **success**.
- PR #148 head `484df068e1ae584d3165c6a29c39a8bf5bb9c41b`: no pull_request workflow run returned for that exact SHA; do not call CI passed.
- PR #149 head `7fb7b7ea946fc3f28c10ab49e256b83cae106d0b`: site-check run 51670589296 **failure**.
- PR #147 head `28b06f32cf6f31167d21bbf62c9fd3cdc1af5394`: site-check run 51669159517 **failure**.
- PR #146 head `e65fbd1bcbdb99083523ab843e21feaafb0f634d`: site-check run 51664841059 **failure**.
- PR #145 head `602df6f98f7ed8d4a50436cf831a1f0bbdfb0a28`: site-check run 51661416977 **failure**.
- PR #144 head `3cb74f11368fdfcb9775e6fd44c346b50316ead1`: site-check run 51651795964 **failure**.
- PR #150 head `14f9ce992fb5e34685684a89483263e092a84acb`: site-check run 51677743480 **failure**; CodeQL run 51677740616 **success**; mirror run 51677738797 **success**.

The PR #150 site-check job ran 179 Python tests and failed nine assertions. Confirmed examples: security-history row count 139 versus stale expected 120; company-name successor rows 14 versus expected 12; structural aggregate 2,706 versus expected 2,838; VFS-0038 historical liquidation crosswalk assertion; SEC-0130 missing VARTA ID; and VFS-0009 provenance assertion. This is a pre-existing/current-main data-quality baseline, not a reason to weaken tests or delete evidence. HTML/browser validation was not reached after the Python test failure.

## Run-02 decision

No additional issuer-level evidence was safely promoted in this reconciliation-only pass. PR #150 remains Draft and unmerged; no main write, merge, deployment, issuer status change, or personal-data ingestion occurred. Next work should be a genuinely new, non-overlapping primary-source annual-report review with page-level findings, not another count-only batch.
