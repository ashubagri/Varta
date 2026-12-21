# Individual Wealth Finder — MCA master-data access boundary and regression update

**Main SHA before handoff:** `0e8501fad0598cf48106daa9116816844e294b70`  
**Repository:** https://github.com/ashubagri/Varta  
**Scope:** Individual Wealth Finder only  
**Date:** 22 December 2026

## Work completed

1. Added a twelfth row to `data/forgotten-shareholders/national-source-coverage-register.csv` documenting the official MCA V3 company/LLP Master Data service route and its access boundary.
2. The MCA V3 FAQ lists “View Company/LLP Master Data” among essential services. The current MCA Corporate Data Management company-master portal presents CAPTCHA before its company-master search/export workflow. This run did not bypass CAPTCHA or claim bulk data extraction.
3. Updated `tools/test_individual_wealth_finder.py` to expect 12 rows in the national source-coverage register and 2,839 mixed rows across the 39 configured registers. The test continues to check exact duplicate full rows.
4. The source observation is grounded in official MCA V3 guidance and the live MCA CDM portal; it is a source-access observation, not new issuer records.

Official references checked 22-Dec-2026:
- MCA V3 service guidance: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/mca-website/v3-website.html
- MCA Corporate Data Management company-master portal: https://mcacdm.nic.in/company-master-details
- SEBI January 2026 Investor Service Request FAQ, page 43: https://www.sebi.gov.in/sebi_data/faqfiles/jan-2026/1767611333081.pdf#page=43
- SEBI current ISIN directory and alphabet-I listing: https://www.sebi.gov.in/isin/ and https://www.sebi.gov.in/isin/isin_i.html

## Prior exact-SHA verification

At `f795da3e04ca9c498994f97cadaed8a9d9ea6ee3`, these checks completed successfully:
- Site checks: run 50916176937.
- Finder live browser acceptance: run 50916176957.
- Pages deployment: run 50916174299 (build, report-build-status and deploy jobs all successful).
- Push / CodeQL: run 50916175676.
- GitLab mirror: run 50916176878.

These results do not apply to the newer source-register/test commits in this handoff. New exact-SHA checks are required.

## Current audit interpretation

- The Finder still has 39 configured public issuer/source registers. Adding a row to the national-source-coverage metadata register does not add a 40th matching register.
- The current regression-test expected total is 2,839 mixed rows. This is not a unique-company, shareholder or investor count.
- MCA master-data access is an official identity-verification route. CAPTCHA/access controls must be respected; no anonymous bulk retrieval or nationwide historical identity crosswalk is claimed.
- The SEBI ISIN directory can support current issuer/security lookup but does not by itself prove historic predecessor/successor continuity.

## Remaining blockers

- Row-level provenance, source vintage, retrieval date and missing-field reconciliation across all 39 registers.
- Primary-source resolution or explicit quarantine of Suven/Cohance CIN, ACC former-name, selected ISIN continuity and exchange-status/date conflicts.
- Full synthetic UI matrix and privacy/accessibility/security checks must remain green on the new exact SHA.
- Independent external human privacy, false-positive and accessibility review has not been obtained.
- User/product-owner acceptance has not been recorded.

## Next action

Verify exact latest-main site checks, Pages deployment, Finder live acceptance, CodeQL and mirror. Then continue the 39-register source-level audit and historical lineage work using lawful primary evidence only. Keep the independent-reviewer gate open until a genuinely independent human publishes signed findings. Do not disable the hourly task or declare full completion while any gate remains open.

The product boundary remains unchanged: public issuer-evidence discovery and official personal-verification guidance, not exhaustive nationwide personal-investor discovery. Private clues stay local; issuer matches are research leads only.
