# Individual Wealth Finder — exact-main acceptance checkpoint

Date: 2026-12-22 23:09 IST  
Repository: https://github.com/ashubagri/Varta  
Main SHA checked: `ceb47aa7556cfec1339e5dfa02abf2e8bd5513fe`

## Exact-SHA workflow evidence
All three push-triggered runs for this exact SHA completed successfully:
- VARTA site checks — run 51111816349: success. The job passed HTML/local-link/XML checks, mobile/tablet rendering, and Finder privacy/failure-state browser tests.
- Individual Wealth Finder live acceptance — run 51111816253: success. It checked out the exact pushed commit, waited for that commit's Pages deployment, and passed the published Finder journey.
- GitLab mirror — run 51111816141: success.

The live acceptance workflow's deployment-wait step passed. No separate Pages-deploy workflow appeared in the exact-SHA push run list; do not describe this as a separate deployment workflow run.

## Current register audit baseline
Re-fetched the current main CSV. It contains 11 register audit data rows (plus header), not 39; 28 configured registers remain without individual audit rows. The 11 rows cover mixed grain types and do not establish 11 unique issuers. The audit explicitly retains unsupported unique-issuer counts as NOT_DERIVED and records row-level source limitations. Do not use mixed record counts as issuer or investor totals.

## Public primary-source check
Rechecked MCA's official change-of-company-information FAQ and approval-services page. MCA's FAQ states that an inter-state or inter-RoC registered-office shift requires MGT-14, INC-23, GNL-1, INC-28 and INC-22. MCA's Approval Services page was last updated 2026-12-20 and lists INC-23 as an application to shift registered office:
- https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/company-services/incorporation/change-company-information.html
- https://www.mca.gov.in/content/mca/global/en/mca/e-filing/approval-services-roc-rd-hq.html

These sources establish the prescribed process only. They do not prove ACC-specific filings, an effective transfer date, or Suven/Cohance ROC history. Those issuer-specific gaps remain quarantined.

## Files changed in this batch
- This handoff only. No product code, register data, or unrelated VARTA work was changed.

## Open release gates
1. Individually audit 28 remaining configured registers with source, row/issuer counts where derivable, vintage, retrieval date, provenance, freshness, access and test outcome.
2. Obtain primary issuer-specific ROC-transfer and legal-identity evidence for ACC and Suven/Cohance; reconcile remaining historical ISIN and exchange status/date conflicts.
3. Re-run and retain the full 14 guided-UI synthetic scenario matrix and complete privacy, false-positive, security and accessibility evidence.
4. Obtain independent human review of the deployed exact SHA and signed written findings. Internal CI/self-review is not independent sign-off.
5. Complete final report only after all gates, including external review and explicit user acceptance, are satisfied.

Product boundary remains public issuer-level evidence discovery plus official personal-verification guidance, not exhaustive personal-investor discovery. Private clues remain local; a company hit is a lead, not proof of ownership or entitlement. No final acceptance claimed.
