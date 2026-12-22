# Individual Wealth Finder — issuer/RTA contact directory audit handoff

Date: 2026-12-23 05:05 IST
Repository: https://github.com/ashubagri/Varta
Main SHA before handoff: `a6a4b008d812739d7cff94931d1e11d75afcaca1`

## Material changes
- Audited `issuer-rta-contact-directory.csv`: 71 rows, 0 duplicate VFS IDs, 0 repeated historical notice-name labels.
- Verified 70 historical company-name entries against SEBI's primary Public Notice on Vanishing Companies dated 14-Sep-1999.
- Separately verified the Jullundur Motor Agency (Delhi) Limited route from an NSE-hosted issuer notice dated 30-Nov-2026 and its FY2025-26 annual report. This is a narrow special-window route for eligible pre-01-Apr-2019 physical transfer requests, open 05-Feb-2026 through 04-Feb-2027; not a generic IEPF claim route.
- Row status distribution: 68 historical rows have no current issuer-specific recipient/direct source URL; Charms Industries has issuer-published RTA name/address but no established historical appointment effective date; Frontline Financial Services remains conflicted; JMA has the later issuer-specific route.
- Unique current legal-issuer count remains `NOT_DERIVED`. The 70 old SEBI notice names and 71 contact-directory rows are not treated as verified current issuers or investors.
- The SEBI notice itself includes director/promoter personal names and addresses; none were copied into this audit/handoff.

## Files changed
1. `data/forgotten-shareholders/individual-wealth-finder-register-source-provenance-audit-2026-12-22.csv`
2. `data/forgotten-shareholders/individual-wealth-finder-register-structural-audit-2026-12-22.csv`
3. This handoff.

## Primary evidence checked
- SEBI, *Vanishing Companies — Public Notice*, 14-Sep-1999: https://www.sebi.gov.in/media/public-notices/sep-1999/vanishing-companies-public-notice_18732.html
- NSE-hosted JMA special-window notice, 30-Nov-2026: https://nsearchives.nseindia.com/corporate/TCIEXP_01122026135511_StockExcahngeIEPFNewspaperInterimDividend19and20.pdf#page=2
- JMA FY2025-26 annual report, RTA/correspondence section: https://nsearchives.nseindia.com/annual_reports/AR_30093_JMA_2025_2026_A_3324796_31072026143958.pdf#page=49
- JMA current RTA/STA investor information: https://www.jmaindia.com/information.php

## Verification and blockers
- Exact parent SHA `7463c4c99680269d607b55471d3d826c7c531267`: VARTA site checks, Finder live acceptance (which waited for that exact commit's Pages deployment and tested the published Finder journey), and GitLab mirror all passed.
- New audit commits require fresh exact-SHA checks. Do not carry parent results forward.
- The 68 historical-name entries remain unverified for current issuer identity/RTA; Charms effective appointment date and Frontline security/issuer conflict remain unresolved.
- 23 configured file audits remain after this batch (the source provenance CSV now has 16 individual audit entries against the 39-file structural inventory; this is not 16 fully verified public issuer registers).
- ACC and Suven/Cohance CIN/ROC lineage, selected ISIN/exchange-status conflicts, complete 14-scenario UI evidence, and privacy/security/accessibility sign-off remain open.
- GitHub issue #128 has no comments. Independent external human review of the deployed exact SHA and written findings/sign-off are still required.
- Next: check workflows for the new main SHA; continue next configured file audit only where primary source and row-grain can be stated accurately; preserve all unresolved rows as unverified/conflicted.

## Product boundary
Public issuer-level evidence discovery plus official personal-verification guidance. A company-name hit is only a lead, never proof of ownership or entitlement. Private personal clues stay local. Not an exhaustive nationwide personal-investor search engine.
