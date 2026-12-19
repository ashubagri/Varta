# Shareholder recovery claim dossier — controlled template

> **Private case artifact.** Complete only in an approved private case environment. Never commit a populated dossier, source document, investor identifier, folio, certificate number, distinctive-number range, address, signature, bank detail or investor-wise filing row to this public repository. This blank template contains no client data.

## 1. Case control
- Opaque case ID:
- Prepared by / reviewer:
- Created / last reviewed (ISO 8601):
- Dossier version:
- Approval state: `draft | review_required | approved_for_client_review | superseded`
- Scope and exclusions:

## 2. Executive status
- Claimant's stated objective:
- Issuer attribution: `identified | provisional | unidentified | conflicting`
- Ownership conclusion: `verified | partial | unresolved | conflicting`
- Dividend/IEPF conclusion:
- Main blockers:
- Next evidence required:

Do not turn an inferred identity, calculated entitlement, OCR output or similarity match into a verified fact.

## 3. Chronology
| Date | Event | Evidence IDs | Status | Notes |
|---|---|---|---|---|
| YYYY-MM-DD | | | not_checked | |

Use source dates as printed. Record retrieval date separately in the evidence index. Do not silently substitute a retrieval date for an event date.

## 4. Issuer and security identity
| Attribute | Candidate value | Primary evidence ID | Status | Conflict / limitation |
|---|---|---|---|---|
| Legal name | | | not_checked | |
| CIN | | | not_checked | |
| Former name / effective date | | | not_checked | |
| Exchange / scrip code | | | not_checked | |
| ISIN / validity dates | | | not_checked | |
| RTA / effective period | | | not_checked | |
| Successor issuer / security | | | not_checked | |

Every edge in the identity graph requires its own primary evidence. Similar names, addresses or directors are discovery clues only.

## 5. Evidence index
| Evidence ID | Document type | Issuer/source | Document date | Retrieval/upload date | Page/row | SHA-256 | Verification status | Reviewer / rationale |
|---|---|---|---|---|---|---|---|---|

Allowed statuses: `verified`, `partial`, `unverified`, `conflicting`, `restricted`, `not_checked`. Preserve original files and OCR text separately; OCR requires human review against the cited page/row.

## 6. Ownership reconstruction
| Event date | Event type | Before quantity | Formula / ratio | Calculated entitlement | Rounding rule | Primary event evidence | Allotment evidence | Status |
|---|---|---:|---|---:|---|---|---|---|

**Mandatory distinction:** calculated entitlement is a calculation, not proof that shares were allotted, credited, dispatched or remain outstanding. Record independent allotment/depository/issuer/RTA evidence separately. Explain unexplained quantity differences rather than forcing a reconciliation.

## 7. Dividend and IEPF ledger
| Financial year | Dividend declared | Due | Paid evidence | Unpaid evidence | IEPF form / SRN | Amount credited evidence | Shares transfer evidence | Status |
|---|---:|---:|---|---|---|---|---|---|

A missing acknowledgement is not proof of payment or non-payment. An IEPF-2 disclosure, IEPF-1/1A credit and IEPF-4 share-transfer statement are different records; do not treat one as a substitute for another.

## 8. Registrar objection resolver
For each objection record:
- Exact objection wording and date (evidence ID/page):
- Exact rule / instruction relied upon (official source and effective date):
- Documents already supplied (evidence IDs):
- Specific deficiency asserted:
- Contradiction or unresolved registrar-ledger question:
- Alternative verification to ask the registrar to consider:
- Draft response:
- Status and reviewer rationale:

Do not promise acceptance, waive a deficiency, or represent that an objection is resolved before written confirmation.

## 9. Unidentified amounts and false-match controls
Maintain one lead per amount/source row. Record amount, currency, source file/page/row, available issuer/folio/year/security identifiers, and independent source hash. Candidate issuer links must remain `provisional` until supported by original company-wise filing or another primary issuer identifier. Explicitly retain `unidentified` when evidence is insufficient.

## 10. Authority routing
| Issue | Responsible organisation | Evidence for route | Official contact source | Verified date | Status |
|---|---|---|---|---|---|

Distinguish issuer, RTA, IEPF Authority, exchange, depository and other authority. Recheck current official contact details before the client sends anything.

## 11. Unresolved discrepancies and missing links
| Discrepancy ID | Competing evidence | What is not established | Source needed to resolve | Owner | Next action |
|---|---|---|---|---|---|

## 12. Client document checklist
- [ ] Original/available share certificate copy inventoried
- [ ] Folio and holding evidence inventoried
- [ ] Historical correspondence inventoried
- [ ] Identity/address forms and verification evidence inventoried
- [ ] RTA objections and replies inventoried
- [ ] Dividend and bank evidence inventoried
- [ ] MCA/IEPF extracts and original company-wise filing references inventoried
- [ ] Corporate-action and successor-security evidence inventoried
- [ ] All OCR fields human-reviewed against page/row citations

## 13. Draft representation
State only facts supported by evidence IDs. Separate confirmed facts, claimant statements, calculations, assumptions and questions. List requested ledger reconciliation and documents sought. Do not attach or transmit anything automatically.

## 14. Human approval gate
- Evidence reviewer:
- Privacy/access reviewer:
- Client approval recorded (where/how, private audit reference):
- Final version hash:
- Approved for client to review/send: `yes | no`
- Approval date:
- External submission performed by client: `not_recorded | client_confirmed`

No external submission, registrar contact or authority filing may be initiated by this template or by automated dossier generation.

## 15. Provenance and limitations
Record each public source with title, URL, publisher, publication/document date, retrieval date, page/row and content hash where available. Mark inaccessible, restricted, incomplete and not-checked sources explicitly. Record the dataset vintage and known coverage limitations. Never claim exhaustive research from a partial workqueue.

## Public-source reference notes (not case evidence)
- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
- MCA IEPF instruction kits: https://www.mca.gov.in/content/mca/global/en/help-faq/e-filing-help-kits/company-efilings/iepf-services.html
- MCA IEPF related services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html

These links identify form purposes and service entry points only. They do not establish any claimant's holding, payment, transfer or entitlement.
