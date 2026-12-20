# Individual Wealth Finder — data model and privacy boundary

## Principles
- Separate **person clues**, **issuer evidence**, **candidate links**, **verified holdings**, and **verified entitlements** as different record classes.
- Public repository contains only public issuer-level records and synthetic fixtures.
- No real shareholder names, family names, addresses, PAN/Aadhaar, folios, DP/client IDs, bank details, signatures, certificates or client correspondence in GitHub.
- No personal query values in URLs, analytics, logs, remote search requests or shared browser storage.

## Public issuer evidence record
| Field | Meaning |
|---|---|
| record_id | Stable VARTA record identifier |
| issuer_id | CIN-keyed issuer identity where verified |
| issuer_name | Name exactly as source prints it |
| aliases | Evidence-backed former/current names |
| evidence_type | IEPF / unpaid dividend / suspense / corporate action / security lifecycle |
| period | Financial year or event date |
| amount_or_quantity | Aggregate only, with unit and source context |
| evidence_status | verified / partial / unresolved / conflicting / restricted / not checked |
| source_title, source_url | Original public source |
| published_at, retrieved_at | Separate dates |
| page_or_row | Exact source locator |
| source_hash | SHA-256 where available |
| scope_note | What the source does and does not prove |

## Private person clue record (browser session only)
Optional fields: name variants, father's/husband's name, old city/address clue, known company, holding type, holder status. Never serialize to a URL, localStorage, sessionStorage, IndexedDB, analytics or server request. Do not store full PAN/Aadhaar, OTP, bank details, signature, full folio/DP credentials or certificate image in this public tool.

## Candidate link
A candidate link is not an ownership record. It must carry:
- clue category and why it appears relevant;
- issuer identity evidence and any ambiguity;
- source evidence references;
- match explanation and confidence rationale;
- explicit false-positive warnings;
- next official verification step;
- state: lead / partially verified / conflicting / rejected / confirmed by authority.

## Ownership and entitlement gates
- Ownership is confirmed only by issuer/RTA/depository/IEPFA records tied to the correct holder and security.
- Entitlement requires verified starting holding, record-date eligibility, operative corporate-action terms, allotment/credit confirmation and dividend payment/transfer reconciliation.
- Calculated share quantity must never be described as actual allotment.
- An empty public search result must never be described as no holding.

## Search architecture
1. Browser may fetch only public issuer-level CSV/JSON indexes.
2. Personal clues remain in memory in the current page; do not transmit them.
3. Company clue may be matched against public issuer names and aliases.
4. Personal investor search is an explicit hand-off to official MCA/IEPFA or issuer/RTA workflow; do not generate undocumented prefilled URLs.
5. Demat search is handed off to the investor's own DP/NSDL/CDSL channel.
6. Restricted or unavailable source is shown as restricted/unavailable, never as a negative result.

## Synthetic test matrix
Exact name, spelling variants, common-name collision, father/husband field distinction, joint holders, former address clue, old company name, merger/successor mapping, physical folio, IEPF transfer, unpaid dividend, suspense account, demat hand-off, deceased holder/legal heir, restricted investor-wise source, no result, duplicate source row, conflicting CIN/ISIN and failed CSV fetch.
