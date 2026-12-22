# Individual Wealth Finder — register provenance field profile

Date: 2026-12-22 11:19 IST  
Repository: https://github.com/ashubagri/Varta  
Branch: main  
Profile commit / base SHA for this handoff: `6988f1bb8429400e454a204bc4fc60cda1421302`

## Work completed

Added `data/forgotten-shareholders/individual-wealth-finder-register-provenance-field-profile-2026-12-22.csv`, a 39-register, row-level schema/population profile built by fetching the current main versions of all 39 configured CSVs and inspecting their actual headers and populated cells.

The profile records, per register:
- row count and exact duplicate full-row count;
- source URL/link fields, rows with any populated URL and number of distinct URL values;
- authority/publisher fields and populated rows;
- source-title fields and populated rows;
- publication/event-date fields and populated rows;
- retrieval/review-date fields and populated rows;
- unique issuer count explicitly marked `NOT_DERIVED`;
- a register-specific gap/caution.

The date column is deliberately named publication/event date, not source-vintage date. Event dates and last-reviewed dates do not prove source freshness.

## Recomputed aggregate observations

- 39 configured registers profiled.
- 2,840 mixed-grain rows across those files.
- 0 exact duplicate full rows in the snapshot.
- 1,942 rows have at least one populated URL/link field (not necessarily a row-specific source document URL).
- 1,018 rows have an explicit authority/publisher/exchange metadata field.
- 553 rows have a source-title field populated.
- 1,718 rows have a populated publication/event-date field.
- 1,595 rows have a populated retrieval/review-date field. A review date is not automatically a retrieval date.
- Unique issuer counts remain `NOT_DERIVED`; mixed evidence, event, alias, cohort and metadata rows cannot be counted as unique issuers by generic name de-duplication.

Four files have no direct URL/link field at all in their current row schema:
- `company-identity-aliases.csv`
- `cse-217-ogd-company-master-candidates.csv`
- `sebi-vanishing-notice-1999.csv`
- `ogd-company-master-candidates.csv`

Other high-priority gaps surfaced:
- `issuer-year-coverage.csv`: 16/352 rows have a document URL; 336 lack one.
- `issuer-rta-contact-directory.csv`: 3/71 rows have evidence/secondary source URLs.
- `issuer-identity-evidence.csv`: 105/115 rows have source URLs; 10 lack them.
- `iepf-issuer-filing-index.csv`: official service URLs exist, but only 28/164 rows have record-specific disclosure title/source evidence; 136 lack disclosure_source_url/title.
- `cse-217-issuer-research-queue.csv`: notice URLs exist, but all 217 candidate_CIN fields are blank.
- `nse-70-cohort-index-crosscheck-2026-12-11.csv`: all 70 nse_order_date values are blank.

These are schema/population observations, not a completed provenance audit. URL presence does not prove source availability, authority, correctness, document vintage or issuer identity.

## Exact-SHA workflow evidence

For base SHA `45c686b55d6e94b3bfcbddb2a05174fe1168d41e`:
- Site checks run 50982511062: success.
- Live Finder acceptance run 50982511074: success.
- GitLab mirror run 50982511100: success.

The live acceptance run passed for that exact SHA. The provenance-profile commit `894d133aabf04a98779bb403af8f57195b9a3158` was corrected to distinguish publication/event dates from source-vintage dates in commit `6988f1bb8429400e454a204bc4fc60cda1421302`. No workflow results were returned yet for the final profile commit at handoff time.

## Files changed

- Added `data/forgotten-shareholders/individual-wealth-finder-register-provenance-field-profile-2026-12-22.csv`.
- Added this handoff.
- No Finder runtime behavior, private investor data, or unrelated VARTA feature was changed.

## Open acceptance gates

- Gate A remains open: actual primary-source title/publisher/URL, publication/source-vintage date, retrieval date, page/row, row grain, missingness, coverage limits and access/test outcome must be completed per register. This profile identifies gaps; it does not close them.
- Gate B remains open: Suven/Cohance, ACC, selected ISIN continuity and exchange status/date conflicts require primary evidence or explicit quarantine.
- Gate C/D require exact-SHA synthetic UI, privacy, security, false-positive and accessibility evidence.
- Gate E remains open: a genuinely independent human reviewer must inspect the deployed exact SHA and publish written findings/sign-off.
- Gate F remains open for the current main SHA until exact-SHA site checks, Pages deployment and live desktop/mobile acceptance pass.
- Gate G remains open until a final report is committed against the exact tested SHA and the user explicitly accepts the product.

## Next action

Prioritise source-row remediation without inventing evidence: first the four registers with no direct row URL, then issuer-year coverage, RTA directory, identity evidence and IEPF disclosure links. For every change, preserve the distinction between event date, source publication/vintage date and retrieval/check date. Keep private investor identifiers local and do not bypass CAPTCHA or restricted services.
