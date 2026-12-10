# Market valuation — authorised data integration contract

Status: **Blocked pending provider agreement and display rights**

## Scope

The valuation layer may display issuer/security-level prices only after an authorised provider confirms the exact instruments, permitted use, refresh frequency, redistribution/display rights, historical retention rights, attribution, user limits, fees and technical access method.

No scraping of NSE/BSE web pages, undocumented endpoints, broker terminals or third-party websites is permitted as a substitute for an agreement.

## Provider onboarding checklist

For each provider, record:

- Legal provider name and contract owner.
- Product/feed name and coverage (listed, suspended, delisted, debt, regional exchanges).
- Exchange/source provenance.
- Real-time, delayed, end-of-day or historical classification.
- Permitted internal use, public display and redistribution separately.
- Rate limits, request quotas, caching/retention rules and attribution.
- Corporate-action adjustment methodology and correction policy.
- Instrument identifiers (ISIN, exchange code, series) and symbol-history mapping.
- SLA, outage process, support contact, fees and contract expiry.
- Security requirements and credential rotation procedure.

## Data model

Each quote observation must retain:

`provider_id, instrument_id, ISIN, exchange, quote_type, price, currency, as_of, received_at, source_timestamp, delay_seconds, adjustment_basis, source_reference, licence_id, quality_status`

Never present a quote without its timestamp, source, quote type and delay status. Do not mix adjusted and unadjusted prices. Do not treat a quote as a recoverable entitlement value.

## Valuation controls

- Link an old certificate/security to a current instrument only through verified corporate-action and issuer identity evidence.
- A missing quote means “not priceable from configured sources”, not zero.
- Delisted/unlisted securities may have no observable market price.
- Cash consideration, fractional shares, rights subscriptions, dividends, tax, interest and IEPF status are separate components; do not silently add them to a quoted price.
- Corporate-action ratios and dates require primary evidence and reviewer status.
- Show a calculation audit trail and source citations.
- Label indicative calculations as estimates, not claim values or legal entitlement determinations.

## Technical architecture

Credentials stay in server-side secret storage. A scheduled/server-side adapter fetches data under the provider's contract, validates schema/timestamps, normalises instrument identifiers, stores licensed observations with retention rules and exposes only fields permitted for display. The public site must not contain provider secrets.

The existing `varta_research.market_quotes` table is currently empty. Its presence does not imply that quotes are connected or licensed. Add provider-specific fields and retention policies only after the contract is reviewed.

## Current decision

Do not activate live or delayed market valuation. No provider agreement, API credential or public display licence is configured. Keep manual/indicative worksheet inputs visibly user-supplied and never label them “live”.
