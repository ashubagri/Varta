# Individual Wealth Finder handoff — ACC lineage reconciliation

Date: 2026-12-22 18:09 IST
Repository: https://github.com/ashubagri/Varta
Parent main SHA: `31ffdf59faee96b448056c227c9f8d0a131606bc`

## Files changed
- `data/forgotten-shareholders/company-name-successor-events.csv` — ACC NAME-0004 evidence refreshed. Original legal name is supported by ACC's BSE-hosted 75th Annual Report 2010 and SEBI 2017 Corrigendum 3. The contrary 2022 SEBI Letter of Offer statement ("ACC Cements Limited") remains explicitly disclosed as a contradictory filing statement rather than silently discarded.
- ACC's FY2023-24 annual report records the registered-office move from Mumbai, Maharashtra to Ahmedabad, Gujarat during FY2023-24 and gives current CIN `L26940GJ1936PLC149771`; FY2024-25 report repeats that CIN. The row now distinguishes old Maharashtra CIN `L26940MH1936PLC002515` from current Gujarat CIN `L26940GJ1936PLC149771`. Exact ROC transfer certificate/effective date remains to be verified from certified MCA evidence.
- The demat_ISIN field was checked and left blank; no CIN was placed in an ISIN field.

## Primary evidence retrieved 2026-12-22
- ACC 75th Annual Report 2010, BSE-hosted, page 14: https://www.bseindia.com/bseplus/AnnualReport/500410/5004101210.pdf#page=14
- ACC Integrated Annual Report 2023-24, NSE archive, page 156: https://nsearchives.nseindia.com/annual_reports/AR_24051_ACC_2023_2024_29052024174559.pdf#page=156
- ACC Integrated Annual Report 2024-25, NSE archive: https://nsearchives.nseindia.com/annual_reports/AR_26474_ACC_2024_2025_A_31052025181613.pdf#page=180
- ACC Integrated Annual Report 2025-26, NSE archive, filed 2026-05-30: https://nsearchives.nseindia.com/annual_reports/AR_29311_ACC_2025_2026_A_13715005_30052026180728.pdf
- Existing SEBI 2017 Corrigendum 3 and SEBI 2022 Letter of Offer remain cited in the row.

## Interpretation
- Original predecessor name: The Associated Cement Companies Limited, supported by issuer history and SEBI 2017.
- The 2022 SEBI filing's "ACC Cements Limited" wording is a conflict that remains visible.
- The CIN difference is consistent with the later registered-office/ROC jurisdiction change; exact certified ROC transfer evidence remains outstanding.
- No old ISIN, certificate continuity, ownership, demat balance or entitlement is inferred.

## Exact-SHA workflow baseline before this batch
At main `9643660ee4985c976411f8ce91193ad217efdaf1`:
- Site checks: PASS (169 tests; HTML/local links/sitemap/mobile/privacy checks passed).
- Finder live acceptance: PASS (exact pushed commit checkout, Pages deployment wait, published Finder journey).
- Pages deployment: PASS.
- GitLab mirror: PASS.
The above applies only to SHA `9643660e...`, not the new commits in this handoff.

## Blockers / next action
1. Run exact-SHA site checks, Pages deployment and Finder live acceptance for the new main SHA.
2. Continue remaining configured register audits and historical security/exchange lineage reconciliation.
3. Independent external human review remains mandatory; no sign-off has been obtained.
4. Preserve product boundary: public issuer-level evidence discovery plus official verification guidance, not nationwide personal-investor discovery.
5. Do not advance unrelated VARTA work or close final acceptance gates prematurely.
