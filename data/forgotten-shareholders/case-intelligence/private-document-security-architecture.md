# Private document security and evidence-ingestion architecture

**Prepared:** 19 December 2026  
**Status:** implementation specification and release gate; not a security certification.

## 1. Non-negotiable boundary

GitHub and the public VARTA website are for public issuer-level research, synthetic fixtures, schemas, tests and non-identifying documentation. They are not a client document store, OCR staging area, private evidence vault or backup.

Until every release gate below passes, keep live upload disabled. Do not accept real certificates, folios, signatures, bank forms, identity documents, private correspondence or investor-wise filing schedules. Do not send client documents to public OCR APIs or analytics. Do not put private filenames, OCR text, thumbnails, document hashes, signed URLs or storage locations in Git, issues, build logs or public telemetry.

A hash supports integrity but is not anonymisation. A predictable document hash may be matched; keep client-document hashes private.

## 2. Recommended trust-boundary architecture

1. **Authenticated portal:** individual accounts, MFA for privileged roles, case-scoped sessions.
2. **Ingestion gateway:** verifies authority/consent, validates detected file type and size, issues random opaque IDs, streams directly to quarantine.
3. **Quarantine:** malware scanning, archive-bomb limits, parser isolation, active-content rejection.
4. **Private object store:** no public ACL, encryption at rest, immutable versions, short-lived signed access only after server-side authorisation.
5. **OCR workers:** isolated jobs, no public inbound access, network egress disabled by default. Any external OCR processor requires documented approval of provider, residency, retention and subprocessors.
6. **Review workspace:** source page shown beside machine-extracted text; OCR remains unverified until a human reviews it.
7. **Evidence service:** source/version/page/row citation, extraction version, review decision and provenance.
8. **Dossier service:** private draft export with visible unresolved items and a named human approval gate.

Public issuer datasets and the website must not share a bucket, index, search endpoint, analytics stream or credentials with private case services. Do not deploy private case services as static GitHub Pages assets.

## 3. Identity, permissions and audit

- Deny by default. Use case-scoped roles: case owner, reviewer, read-only auditor and platform administrator.
- Platform administration must not automatically grant case-content access.
- Authorise every read, thumbnail, OCR result, download, edit, export and deletion server-side. An opaque document ID is not authorisation.
- Require MFA for administrators and dossier exporters; prohibit shared operator accounts.
- Log actor, opaque case/document ID, action, UTC timestamp, outcome and version. Never log contents, signatures, bank data, tokens or signed URLs.
- Keep append-only, tamper-evident audit events; alert on bulk reads, repeated denials and unusual exports.
- Record client authority, consent, purpose, permitted recipients and expiry before ingestion.

## 4. Encryption and key management

Use TLS 1.2 or later in transit; managed KMS encryption for objects, database fields and backups. Separate production, staging and backup key contexts. Record key version, rotate on schedule and on suspected compromise, and test recovery. Store secrets only in a managed secret store, never in Git, workflow logs or client bundles.

## 5. Private document inventory

Each immutable document version should have these private metadata fields:

| Field | Required meaning |
|---|---|
| case_id / document_id | Random opaque IDs; no claimant identity encoded |
| document_type | Certificate, issuer letter, ISR form, RTA objection, dividend record, MCA/IEPF extract, etc. |
| original_filename | Private display metadata only |
| detected_media_type / byte_size | Server-detected type and measured size |
| content_hash | SHA-256 or stronger integrity digest; private only |
| uploaded_at / uploaded_by | Server UTC time and authenticated actor |
| source_origin / source_date | Stated source and document date; unknown remains explicit |
| consent_reference | Private authority/purpose record |
| object_version / key_version | Immutable storage and encryption versions |
| scan_status | pending, clean, rejected, error |
| extraction_status | not_started, queued, extracted, review_required, reviewed, failed |
| access_class | Restricted case data; never public |

Preserve original bytes. Redactions, corrections and re-uploads create linked versions; never silently replace the source.

## 6. OCR and human review

1. Validate authority, size and detected type; quarantine until malware scan completes.
2. Reject unsupported, malformed or encrypted files into restricted manual review; isolate parsers and cap decompression/processing.
3. Create a page inventory. For PDFs cite page; spreadsheets cite sheet, row and cell range; images cite page/image ID.
4. Record OCR engine/version, language settings, processing time and extraction version.
5. Mark all OCR text **machine-extracted / unverified**. OCR cannot authenticate a signature, prove ownership/payment/allotment or decide legal sufficiency.
6. Show source and extraction side by side. Reviewer records accepted text, corrections, unreadable spans, rationale and timestamp.
7. Link every assertion to exact document version and page/row/cell. Reprocessing creates a new version and preserves earlier outputs.
8. Require explicit human review, and a second check where ambiguous handwriting or digits affect folio, amount, distinctive number, entitlement or authority routing.

## 7. Evidence ledger and status control

Use the existing statuses exactly: `verified`, `partial`, `unverified`, `conflicting`, `restricted`, `not_checked`.

Every assertion records proposition, evidence ID/version, issuing source, source date, retrieval/upload date, page/row/cell, reviewer, review time, status rationale, contrary evidence, missing link and next action. Status changes are attributable and preserve prior decisions. Do not substitute a numeric confidence score for the evidence chain.

Keep these propositions separate: calculated entitlement, actual allotment, dividend declared, dividend paid, dividend unpaid and transfer to IEPF. Missing acknowledgement is not proof of payment or non-payment.

## 8. Isolation and false-match controls

- Never use claimant name, PAN, address, folio or certificate number as a case key, URL slug or public search field.
- Each unidentified amount is an immutable separate lead. Similar amounts, names or addresses never create issuer links.
- Require a primary issuer identifier or documented primary-evidence chain before changing issuer from `unidentified`.
- Public issuer identity nodes may be referenced by stable public ID, but private investor-to-issuer edges remain in the private case boundary.
- Deduplication may suggest candidates for human review; it must never merge cases or evidence automatically.

## 9. Dossier and external-action gate

A dossier is a draft, not a legal conclusion. Include chronology, evidence index and citations, reconciled holding/dividend events, calculations and rounding, unresolved conflicts, missing documents, authority-routing rationale and proposed representation.

Before export, show the complete draft and attachments, flag all unresolved evidence, confirm recipient and purpose, minimise/redact irrelevant data, record a named human approver and timestamp, create an immutable export version and audit event, and mark it **DRAFT — HUMAN REVIEW REQUIRED**.

No automatic email, registrar contact, IEPF submission or exchange filing is in scope. Approval to generate a draft is not approval to send it.

## 10. Retention and incident response

Define client-facing retention by document category and legal purpose before launch. At expiry or valid deletion request, revoke access, delete primary objects and derived OCR/thumbnails/caches/exports/indexes, expire or cryptographically erase backups under a documented lifecycle, and record outcomes and exceptions. Keep only minimum lawful audit metadata, without document content.

Maintain a tested response plan for containment, credential/key revocation, log preservation, impact assessment, notification decisions and recovery.

## 11. Production release gates

Live upload remains disabled until all are checked:

- [ ] Threat model and data-flow diagram reviewed.
- [ ] Hosting, residency, processor/subprocessor and OCR provider approved.
- [ ] MFA, case-scoped authorisation and deny-by-default tests pass.
- [ ] Private storage, KMS, rotation and backup recovery tested.
- [ ] Malware scanning, parser sandbox and upload limits tested.
- [ ] No-PII logging, telemetry, analytics and URL tests pass.
- [ ] Page-level provenance and OCR review audit tests pass.
- [ ] Cross-case isolation and false-match negative tests pass.
- [ ] Retention, deletion, export and incident-response drills pass.
- [ ] Independent security/privacy review completed and findings closed.
- [ ] Human approval gate verified for every external-use dossier.

## 12. Required synthetic negative tests

Reject or preserve unresolved when:
- a client document or claimant identifier appears in public repository paths, artifacts, logs or issues;
- OCR becomes verified without a human reviewer;
- a user reads a document ID belonging to another case;
- a signed URL works after expiry or access revocation;
- similar name/address links two unidentified amounts;
- calculated entitlement is described as proof of allotment;
- missing dividend acknowledgement is treated as proof of payment/non-payment;
- a dossier is transmitted without a named approval event.

## 13. Official IEPF workflow references

MCA's current public guidance lists IEPF-1, IEPF-1A, IEPF-2, IEPF-4 and IEPF-5. Its FAQ describes mandatory investor-wise Excel attachments and validation in the V3 IEPF-2 and IEPF-4 process. These private investor-wise rows must never be copied into this public repository.

- MCA IEPF FAQ: https://www.mca.gov.in/content/mca/global/en/help-faq/faqs/iepf-website.html
- MCA IEPF services and instruction kits: https://www.mca.gov.in/content/mca/global/en/help-faq/e-filing-help-kits/company-efilings/iepf-services.html
- MCA IEPF related services: https://www.mca.gov.in/content/mca/global/en/mca/iepf-related-services.html

**Source check:** 19 December 2026. Verify the relevant current instruction kit and rules before implementing a filing workflow or preparing any client representation.
