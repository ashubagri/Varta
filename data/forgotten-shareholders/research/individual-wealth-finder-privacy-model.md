# Individual Wealth Finder — privacy and threat model

**Status:** Static, browser-only discovery workflow. No server-side personal-data feature is enabled.
**Reviewed:** 20 December 2026
**Scope:** `individual-wealth-finder.html` and the public issuer/source registers it reads.

## 1. Data boundary

The Finder is a static GitHub Pages application. It reads a fixed allowlist of public issuer/source CSV files using read-only GET requests. Personal clue fields are held only in the current browser page's JavaScript memory. They are not used to query VARTA's public registers.

Personal clues currently available as optional local notes:
- One holder-name spelling and other name spellings / previous names.
- Father's name or husband's name, with the relationship kept as a separate choice.
- Former city/locality clue.
- Non-identifying certificate description such as approximate year or face value.
- Holding category and original-holder status.

The only clue used for VARTA matching is the current or historical **company name**. A company-name result is an issuer-level research lead, never proof of an individual's ownership, allotment, unpaid dividend or entitlement.

The Finder does not request PAN, Aadhaar, OTP, bank credentials, signatures, complete folio numbers, DP/client IDs, certificate numbers, distinctive-number ranges or certificate-image uploads.

## 2. Threat model

| Threat | Control in current static design | Residual limitation |
|---|---|---|
| Accidental personal-data transmission | Personal fields are not included in fetch URLs or request bodies; only fixed CSV GET requests are made. | A compromised browser/device or malicious extension can read page memory. |
| Query leakage through URL/referrer | No query-string or hash encoding of clues; external links use `noopener noreferrer`. | Users may independently copy/paste their clues into third-party official portals. |
| Browser persistence | Text clues use `autocomplete=off`; no localStorage, sessionStorage, IndexedDB, cookies or service-worker data store is used; Clear resets fields. | Browser/OS memory, accessibility tooling or screenshots are outside VARTA's control. |
| Public-index exposure | Only public issuer-level records are loaded; no investor-wise IEPF attachments or client records are included. | Public issuer datasets can still be incomplete, stale or contain unresolved identity candidates. |
| Malicious CSV link / script injection | Fixed source-file allowlist, HTTPS-only source links, rejection of embedded credentials/non-standard ports/localhost, escaped rendered text. | Source integrity still depends on repository review and GitHub access controls. |
| False issuer identity | Name matching is restricted to issuer-name/alias fields; legal suffix and Private Limited distinctions are preserved; conflicting candidates remain separate. | Name similarity is not legal proof; CIN/scrip/ISIN and primary documents must be independently checked. |
| Restricted portal access | Official investor searches are hand-offs; no CAPTCHA, login, paywall or access-control bypass. | Official service availability and field requirements can change. |

## 3. Consent and data minimisation

- Personal clues are optional and local-only. The user decides whether to use them as private notes.
- Company name is required only to search the public issuer registers; blank company name directs the user to official personal-search routes.
- Personal name variants and father/husband relationship are not automatically combined or scored by VARTA.
- Certificate notes must remain non-identifying; do not enter full certificate/folio/DP identifiers.
- No personal-data upload, account, profile, server-side search, analytics event or public query URL exists in this release.
- A missing VARTA result must never be interpreted as proof that no shares or dividends exist.

## 4. Encryption and access control

**Current state:** no server-side personal data is stored. Static pages and source links use HTTPS where available. There is no VARTA account system or private case database in this feature.

**Mandatory before any future server-side personal-data feature:**
1. Document a separate data-flow and threat model and obtain explicit informed consent for each purpose.
2. Minimise fields; reject PAN/Aadhaar/OTP/bank credentials and avoid storing full folio/DP identifiers unless a separately approved, legally justified workflow requires them.
3. Encrypt data in transit and at rest using managed keys/envelope encryption; define key rotation and secrets management.
4. Require authenticated accounts, MFA, least-privilege RBAC, tenant isolation, scoped service identities and reviewed administrative access.
5. Prohibit public indexing, public Git, analytics, query URLs and application logs containing raw identity clues.
6. Define retention periods, user export, verified deletion from primary stores and backups, and documented deletion evidence.
7. Keep tamper-evident audit metadata for access/actions without recording raw investor identifiers.
8. Complete security review, penetration testing, incident/breach response planning and legal/privacy review before launch.

These future controls are requirements, not claims that a private backend already exists.

## 5. Retention and deletion

No VARTA server-side personal record is created. Clues remain in page memory until the user presses **Clear clues** or closes/reloads the tab. The Clear action resets text fields and selects. No browser storage API is used.

## 6. Official verification boundary

Personal investor-level checks must be completed by the individual through the official IEPFA/MCA, issuer/RTA or authorised NSDL/CDSL/Depository Participant route. VARTA does not log in, submit claims, contact registrars or act as a government service or claim agent.

## 7. Release acceptance checks

The browser suite must verify:
- Personal sentinel values do not appear in network URLs or request bodies.
- Only fixed public issuer/source CSV GET requests occur.
- No personal values are stored in localStorage, sessionStorage, IndexedDB or cookies.
- Personal fields and family relationship clear correctly.
- No personal clue is put in the page URL.
- External source links reject unsafe schemes.
- Source register failures are shown as partial coverage, not a no-match.
