# Individual Wealth Finder — 22 Dec 2026 source metadata correction

**Repository:** https://github.com/ashubagri/Varta  
**Branch:** main  
**Source-register correction SHA:** `179b8f04acd1a9eca32556f06df1a468c69e5edc`

## What changed

Corrected the newly added SEBI FAQ source label in `data/forgotten-shareholders/national-source-coverage-register.csv` to match the official document title: **FAQs with respect to Investor Service Requests processed by Registrar to an Issue & Share Transfer Agents (RTAs)**, dated 05-Jan-2026. The entry now identifies Q105 as the company/dividend/RTA route question and avoids describing the document as a generic investor FAQ.

Official PDF: https://www.sebi.gov.in/sebi_data/faqfiles/jan-2026/1767611333081.pdf#page=43  
Publisher: SEBI. Retrieval observation: 22-Dec-2026.

## Evidence boundary

The PDF supports official hand-off guidance. It is not an issuer register, investor-wise record, ownership proof or entitlement record. It does not add a 40th Finder register; the configured register count remains 39.

## Tests and deployments

Before the source-register addition, main SHA `94bbf6035aa9352e3c7802f41f74fed6cfb0fe28` had:
- Finder live acceptance run 50881440464 — success.
- Site checks run 50881440469 — success.
- GitLab mirror run 50881440450 — success.

Those results do not transfer to SHA `179b8f04acd1a9eca32556f06df1a468c69e5edc`. Exact-SHA site checks, Pages deployment and live-browser acceptance remain to be rechecked.

## Remaining blockers

- Full row-level provenance/freshness across all 39 registers.
- Primary-source resolution or quarantine of historical CIN, former-name, ISIN lifecycle and exchange status/date conflicts.
- Independent human privacy, false-positive and accessibility review of the deployed exact SHA.
- Explicit user/product-owner acceptance.

No private investor data was accessed or added. No unrelated VARTA work was advanced. Keep the hourly task enabled while any completion gate remains open.
