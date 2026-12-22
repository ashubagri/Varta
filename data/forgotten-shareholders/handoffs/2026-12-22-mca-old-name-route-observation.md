# Individual Wealth Finder — MCA old-name route observation handoff

**Repository:** https://github.com/ashubagri/Varta  
**Branch:** main  
**Main SHA before handoff:** `e66c7be9fabc97a48783362dfff60d63aa969cc7`  
**Date:** 22 December 2026  
**Scope:** Individual Wealth Finder only.

## Files changed
- `data/forgotten-shareholders/research/official-source-observation-2026-12-22-0003.md`

## Material evidence update
Added a current official MCA Find CIN interface observation:
- URL: https://www.mca.gov.in/content/mca/global/en/mca/fo-llp-services/findCinFinalSingleCom.html
- Retrieved: 22-Dec-2026.
- Interface exposes a distinct old-company/LLP-name search and result fields for old name, new name, current company name, CIN/LLPIN, start date, end date and status.
- CAPTCHA is displayed. No CAPTCHA was solved or bypassed; no issuer search was submitted and no company-specific result is claimed.
- This provides a concrete official route for further verification of the ACC and Suven/Cohance name/CIN discrepancies, but resolves neither conflict.
- Legacy MCA21 help p.29 also describes existing-name and old-name Find CIN routes: https://www.mca.gov.in/MCA21/dca/WebHelp/Help_MCA21_English.pdf#page=29. Treated as procedural background, not current result evidence.
- Reaffirmed the SEBI alphabet-I listing for IB Infotech/formerly Indian Beverages and the distinction between equity ISIN and Demat ISIN.

## Exact-SHA tests
At prior main SHA `e9e9f43166f8fdc662e6a8babdcb17361b4789bb`, the following exact-SHA runs all passed:
- Pages deployment: run 50926812110.
- Site checks: run 50926814751.
- Finder live acceptance: run 50926815005.
- Push/CodeQL: run 50926813214.
- GitLab mirror: run 50926814725.

The evidence-report update SHA `e66c7be9fabc97a48783362dfff60d63aa969cc7` and this handoff SHA require their own exact-SHA checks; no prior workflow result is carried forward.

## Open gates
1. Row-level provenance and freshness for all 39 configured public registers.
2. Primary evidence for and resolution/quarantine of Suven/Cohance CIN, ACC former-name, Infosys old/current ISIN lifecycle, and exchange status/date conflicts.
3. Full synthetic UI, privacy, false-positive, security and accessibility verification on the final SHA.
4. Independent external human privacy/false-positive/accessibility sign-off. Not obtained; no self-certification.
5. Explicit user/product-owner acceptance.
6. Final SHA-specific Pages deployment and published desktop/mobile live acceptance.

## Next action
Check the workflow results for the report-update SHA and handoff SHA. Continue the register-level provenance audit and seek primary issuer/security evidence for unresolved lineage only. Do not attempt CAPTCHA bypass. Keep the product boundary explicit: public issuer-evidence discovery plus official personal-verification guidance, not exhaustive personal-investor discovery. Keep the hourly automation enabled while any gate remains open.
