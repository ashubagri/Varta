# Private family / shareholder research — security blueprint

Status: **Design only — not activated**

## Product boundary

The public VARTA GitHub Pages site and public Git repository must never accept, index, search, display or store identifiable shareholder/family records. The public archive remains limited to corporate identity, security identity, official issuer disclosures and aggregate public statistics.

No family-name search, surname + PIN search, genealogy graph, holder matching, public uploads, certificate image hosting, folio lookup, PAN/Aadhaar search or public personal-data API is permitted.

## Separate deployment required

Any future private research service must be a separate application and backend, not a hidden page or JavaScript module on GitHub Pages. It must have:

- Private authenticated API; no public read endpoints.
- Server-side authorisation on every object and operation.
- Tenant/family-level isolation with explicit role permissions.
- Encryption in transit and at rest; managed secrets; key rotation.
- Private object storage with short-lived signed access, malware scanning and file-type/size limits.
- Audit logs for access, edits, exports and deletion; logs must not contain document contents or full identifiers.
- Rate limits, abuse detection, backup encryption, tested restore and incident response.
- No third-party analytics, advertising pixels or public search indexing in private routes.
- Separate production and test environments with synthetic test data only.
- Documented retention schedule and deletion propagation to replicas/backups as technically feasible.

## Consent and legal gates

Before any personal data is collected, require a documented legal assessment of the applicable Indian data-protection framework and current commencement dates, the lawful basis/purpose, notice, consent where required, data minimisation, accuracy, retention, deletion, grievance handling, processor contracts and cross-border hosting implications.

The user must affirm that they are authorised to submit each record and have the required consent/authority from the relevant holder, legal heir or representative. Consent must be specific, informed, recorded, revocable and linked to the purpose. A user ticking a generic box is not enough for sensitive/high-impact processing.

For deceased holders, do not assume the uploader is the legal heir or authorised representative. Require the official issuer/RTA/IEPF documentation route; VARTA must not adjudicate succession.

## Data minimisation

Collect only fields essential to a specific user-requested research task. Prefer redacted certificate images and masked identifiers. Do not collect Aadhaar, full PAN, bank passwords, OTPs, UPI PINs, DSC private keys or portal passwords. Do not request original certificates to be uploaded or sent to VARTA.

Do not use family records to train models, enrich commercial datasets, create public profiles, sell leads or advertise claim services.

## Human review and output controls

Every match is a candidate, not proof of ownership. Show match rationale, source, confidence limits and conflicts. No automatic entitlement decision, legal-heir determination, transfer instruction or claim submission. Exports must be user-initiated, watermarked where appropriate and audited. Provide correction and deletion request routes.

## Minimum release checklist

A private service remains blocked until all are true:

1. Separate private hosting and threat model approved.
2. Data-protection/legal review completed and documented.
3. Privacy notice, consent records, grievance and deletion workflows implemented.
4. Authentication, MFA, tenant isolation and object-level authorisation tested.
5. Encryption, secrets management, audit logging and incident response tested.
6. Secure upload scanning, retention, backup and deletion controls tested.
7. Independent security assessment and remediation completed.
8. User-facing limits and non-legal/non-claim-agent disclaimers reviewed.

## Current implementation facts

The existing Supabase `varta_research` schema is a foundation for corporate research only. Its tables are empty and its integration registry does not mean an external data feed is connected. Do not add holder-level records to those tables. A separate private schema/project and server-side service are required after approval of the gates above.

**Decision:** remain design-only. This is a deliberate safety and privacy control, not a missing public-site feature.
