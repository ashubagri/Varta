# VARTA 48-hour database sprint — Pashupati Cables batch 12

**Date:** 25 December 2026, 02:19 IST  
**Repository:** `ashubagri/Varta`  
**Base main SHA:** `69cff183e8f3f744c57cd1fd329d9d521db09d03`  
**Branch:** `research/pashupati-sebi-history-triage-2026-12-25`  
**PR:** [#146 — Draft, open, unmerged](https://github.com/ashubagri/Varta/pull/146).

## Fresh baseline recount

Re-fetched main and parsed the live CSVs.

| Register metric | Current main |
|---|---:|
| Issuer-year rows | 352 |
| Annual reports not yet checked | 331 |
| Blank annual-report document URLs | 336 |
| Issuer/RTA directory rows | 71 |
| Verified | 2 |
| Pending | 68 |
| Conflict | 1 |

The user's 329 / 334 / 3 / 67 / 1 starting figures belong to unmerged PR #142, not production main. These counts are structural workqueue states, not legal verification or nationwide coverage.

## Work completed

- Reviewed official SEBI WTM/RKA/CFD/151/2016 order for Pashupati Cables Limited.
- Captured the historical BSE delisting date as a statement reproduced in the SEBI order (15-Mar-1999), not as an original BSE order.
- Captured the SEBI order's account of the company's submissions and Western Regional Task Force status through FY2014-15.
- Reconciled the order's exact issuer name with the existing MCA OGD / MCA 1994 exact-name candidate while explicitly preserving the unproven CIN/security continuity.
- Updated one existing identity-evidence row; did not add or mark annual reports reviewed.
- Added a page-aware audit note.

## Files

1. `data/forgotten-shareholders/issuer-identity-evidence.csv`
2. `data/forgotten-shareholders/research/register-audits/pashupati-cables-sebi-history-triage-2026-12-25.md`
3. This laptop-ready handoff.

## Source

SEBI official order: https://www.sebi.gov.in/sebi_data/attachdocs/1477050739633.pdf#page=8

MCA OGD catalogue: https://data.gov.in/catalog/company-master-data

MCA 1994 registration list: https://www.mca.gov.in/Ministry/pdf/llpreg_1994.pdf

## Exact commit / checks

- CSV update commit: `4c7545e5746f22a72f14db83a397d34a03d49b58`
- Updated CSV blob: `c85c162652d6de074528ba036e49f01f86d77603`
- Branch base: exact main SHA above.
- Exact PR head before this handoff refresh: `d69251b620c05bc2fa48e90ef878d43b515839d5`.
- Exact-head workflow lookup after PR creation returned no workflow runs yet; CI is pending, not passed.
- No local dependency installation or untrusted code execution.

## Blockers

- Original BSE delisting order not obtained.
- MCA CIN/name history continuity to the 1999 SEBI issuer reference remains unproven.
- Five FY2021-22 to FY2025-26 annual reports remain unchecked; no official report URLs found in this batch.
- Current RTA not verified.
- Original issuer-specific IEPF-2/IEPF-4 receipts not verified.
- Existing PR #145 exact-head site workflow failed at Python maintenance-tool compilation; HTML, sitemap and browser checks were skipped. Its job log did not provide a traceback URL.

## Next steps

1. Re-fetch PR #146's updated exact head and obtain its exact-SHA CI result; investigate any Python compilation failure rather than weakening assertions.
2. Continue annual-report retrieval for the highest-value unchecked issuers using official issuer/exchange sources.
3. Investigate the one RTA conflict without forcing a resolution.
4. Keep the 39-register and Finder acceptance gates separate; no nationwide completeness claim.

## Change control and privacy

No main write, merge, deployment, claim, email, registrar contact, login/CAPTCHA bypass, undocumented scraping or unlicensed market-data use. No investor personal data was accessed or copied. PR must remain Draft.
