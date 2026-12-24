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
