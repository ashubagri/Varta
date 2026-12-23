# Individual Wealth Finder — exact-main RTA workflow recheck handoff

Date: 2026-12-23 09:01 IST
Repository: https://github.com/ashubagri/Varta
Main SHA before this handoff: `95d7d9d9530f8816b7742eb238178451d2c4368c`

## Material work
- Re-fetched current main history, the RTA source CSV, detailed RTA audit note, previous handoff and independent-review issue #128.
- Confirmed latest main before this handoff was `95d7d9d9530f8816b7742eb238178451d2c4368c`.
- Recounted the RTA contact CSV: 5 observations, 0 exact duplicate rows, 4 distinct issuer labels, 4 populated CIN values (Infosys blank); the two Vesuvius rows are separate historical/current RTA observations.
- Added exact-SHA workflow evidence to `data/forgotten-shareholders/research/register-audits/issuer-rta-contacts-2026-12-23.md`.

## Files changed
- `data/forgotten-shareholders/research/register-audits/issuer-rta-contacts-2026-12-23.md` (append exact-main workflow recheck and ledger-path limitation).
- This handoff.

## Exact-SHA workflow evidence
For prior main SHA `924c08b552312aa91031a84a3be5a6672b84c8cf`:
- VARTA site checks: run 51228846276 — success.
- Individual Wealth Finder live acceptance: run 51228846207 — success.
- GitLab mirror: run 51228846327 — success.

These results do not certify the later documentation commit `95d7d9d9...` or this handoff commit. No code/browser tests were changed in this documentation-only batch.

## Audit and review status
- RTA audit remains supplementary. The previously assumed paths for the consolidated 39-file structural/provenance CSV ledgers returned GitHub 404; do not increment the earlier 18/39 count or assert a refreshed denominator until the current paths are located and fetched.
- Vesuvius RTA transition is supported by the issuer's 13-May-2026 NSE filing (effective 08-May-2026) and 12-Oct-2026 issuer filing. Frontline's current RTA remains unverified; Infosys CIN is absent from this register.
- Issue #128 remains open with zero comments and no independent reviewer sign-off.

## Next action
Locate the actual current 39-file audit ledger paths from the repository tree/search, re-fetch them from latest main, then reconcile the RTA observation without conflating contact rows with unique issuers. Continue primary-source lineage and synthetic/privacy/accessibility evidence work. Do not merge unrelated open PRs.

## Product boundary
Public issuer-level evidence discovery plus official personal-verification guidance. Private personal clues remain local. A company match is a lead, not proof of ownership or entitlement. This is not an exhaustive nationwide personal-investor search engine.
