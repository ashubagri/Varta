# VARTA handoff — annual-report and RTA evidence batch (25-Dec-2026)

**Repository:** https://github.com/ashubagri/Varta  
**Base main SHA:** `69cff183e8f3f744c57cd1fd329d9d521db09d03`  
**Branch:** `research/emrock-reviewed-coverage-rows-2026-12-24`  
**Branch head immediately before this handoff commit:** `dbf120d788f2dc8b57460f48d9ea8adc9708c6c0`  
**PR:** https://github.com/ashubagri/Varta/pull/142 (keep Draft; no merge)

## Completed in this branch

- VFS-0018 Emrock: reviewed FY2024-25 and FY2025-26 issuer-hosted annual reports; updated the two existing annual-report rows and RTA evidence.
- VFS-0013 Crystal Business System (formerly Sadhna Broadcast): reviewed issuer-hosted annual reports for FY2021-22 through FY2025-26; updated five existing annual-report rows, the issuer/RTA directory, RTA-0008, issuer identity evidence and issuer verification register.
- VFS-0013 name chain recorded as issuer-published evidence: Chirau Finance Investment and Leasing Company Limited → Chirau Broadcast Network Limited → Sadhna Broadcast Limited → Crystal Business System Limited; repeated CIN L92100DL1994PLC059093. Certified ROC documents and historical security/ISIN continuity remain open.
- Rechecked all 39 configured public CSV registers structurally at the prior branch snapshot; the only row-count change since that snapshot is issuer-rta-evidence.csv +1. New total: 2,861 mixed-grain rows; zero exact duplicate full rows within the files. This is not a provenance/freshness sign-off.

## Current branch counts

- Annual-report coverage: 352 rows; 315 Not yet checked; 3 not applicable after dissolution; 29 reviewed. Raw blank document URLs: 323; 320 actionable missing report URLs after excluding the 3 not-applicable periods.
- RTA directory: 71 rows; 7 verified; 62 pending; 1 conflict; 1 not applicable.
- Issuer/RTA evidence: 11 rows.
- Issuer security history: 140 rows, 0 exact duplicate full rows.
- These are branch counts; main remains at its last fetched baseline until merge.

## Tests and workflow

- Updated CI assertions to the verified register row counts and explicit external-only security-reference caveats.
- Latest exact-head VARTA site-check workflow must be fetched after this handoff commit. Do not claim CI green until the exact current head has a completed successful run. Earlier runs failed on stale tests; their browser, HTML and sitemap steps were skipped.
- No deployment, no main write and no merge.

## Remaining blockers

- Original issuer-specific MCA IEPF-2/IEPF-4 receipts are not verified.
- Certified ROC name-change certificates and historic BSE/MSEI security/ISIN continuity are not verified.
- RTA appointment effective dates/current resolution are not verified.
- Annual-report queue still has 320 unchecked rows and 325 missing document URLs; RTA directory still has 64 pending and one conflict.
- External independent privacy/false-positive/accessibility review and Finder acceptance gates remain open.

## Next action

Fetch the exact current main SHA, PR #142 head and exact-head workflow runs; inspect any remaining failing test or workflow logs; continue issuer-by-issuer primary-source annual-report review without changing statuses unless supported by the documents.
