# Scientific / Financial Research Report — WAP-Only Price Analytics

**Date:** 2026-12-24  
**Status:** Methodology and data-readiness report; empirical security conclusions are blocked pending a user-supplied or properly licensed dataset.  
**Production baseline:** `main` at `28dd4cfd42024044f71437b6bbca292653bd181e`.

## 1. Executive finding

No empirical stock or portfolio conclusion is supportable from the current repository snapshot. The repository's market-data integration contract states that no provider agreement, API credential or public display licence is configured and that `varta_research.market_quotes` is empty. No licensed market dataset was supplied with this remediation task. Therefore this report does **not** invent prices, calculate live indicators, rank securities, or issue buy/sell recommendations.

The report establishes a reproducible calculation protocol and a synthetic arithmetic check so that a real study can begin immediately when a lawful dataset is supplied.

## 2. Research question and scope

The planned study is a technical-market screening and trend analysis using daily weighted-average price (WAP), represented by the source field `VAvg`. Daily moving averages must be calculated from daily `VAvg` only. Daily closing price is never a substitute for missing WAP.

This document is not a valuation opinion, a forecast, or a statement of investment suitability. It does not assert that a particular security meets any screen.

## 3. Minimum input contract

Each observation must identify:

| Field | Requirement |
|---|---|
| Instrument identity | Stable instrument ID, issuer/security name, exchange and ISIN where available |
| Session date | ISO date in the exchange's trading calendar |
| Daily WAP | Numeric `VAvg`, positive, in a stated currency/unit |
| Source | Provider/source name, original file name and source URL or licensed feed reference |
| Quote metadata | EOD/delayed/real-time classification, source timestamp, received timestamp |
| Adjustment basis | Adjusted or unadjusted; corporate-action methodology must be stated |
| Rights | Licence/contract identifier and permitted internal/display/retention use |
| Integrity | Original file SHA-256, row count, schema version and import timestamp |

If using the Trend7-style daily export, the expected price fields are `DataTime`, `OpenRate`, `HighRate`, `LowRate`, `CloseRate`, `VAvg` and `Trades`. The `VAvg` field is the only input to daily price moving averages. OHLC fields may be used for separate range/quality checks, not as a replacement for WAP.

## 4. Calculation specification

Let `W_t` be the daily WAP (`VAvg`) for trading session `t`.

### Simple moving average

[
`SMA_n(t) = (W_t + W_(t-1) + ... + W_(t-n+1)) / n`
]

### Exponential moving average

[
`alpha = 2 / (n + 1)`

`EMA_n(t) = alpha * W_t + (1 - alpha) * EMA_n(t-1)`
]

Seed the first EMA value with the arithmetic mean of the first `n` valid WAP observations. Thereafter apply the recurrence in chronological session order.

### Example screen logic

If the selected screen uses a 50/100-session trend filter, evaluate:

`W_t > EMA50_WAP(t) > EMA100_WAP(t)`

Do not silently retain a legacy `Close > EMA50 > EMA100` condition when the EMA inputs are WAP-derived. The compared current price must also be WAP for this consistently WAP-based rule.

Any additional RSI, ADX, volume, delivery, or weekly condition must have its own explicit input definition, period, initialization, adjustment basis and missing-data policy. Do not mix fields or timeframes without documenting the transformation.

## 5. Data-quality and fail-closed rules

1. Reject blank, null, non-numeric, zero or negative WAP values.
2. Reject duplicate instrument/session keys; do not average duplicate rows automatically.
3. Require chronological ordering and a declared exchange calendar. Do not synthesize missing sessions.
4. If WAP is missing, mark the indicator unavailable for that session/window. **Never substitute daily Close, Open, High, Low, a previous WAP, or an external guessed price.**
5. Do not calculate an `n`-session average until `n` valid WAP observations exist.
6. Keep adjusted and unadjusted series separate. A corporate-action adjustment must be sourced, dated and reproducible.
7. Where same-basis OHLC is available, flag a WAP outside the day's Low–High range for review; do not auto-correct it.
8. Preserve the raw source file and hash. All transformations must be reproducible from that immutable input.
9. A missing quote means “not priceable from the configured source”, never zero.
10. No web scraping, undocumented exchange endpoint, broker-terminal extraction or unlicensed redistribution is allowed.

## 6. Synthetic arithmetic verification (not market data)

The following values are deliberately synthetic and exist only to check the formulas:

| Session | Synthetic WAP |
|---:|---:|
| 1 | 100 |
| 2 | 102 |
| 3 | 104 |
| 4 | 106 |
| 5 | 108 |
| 6 | 110 |

- Five-session SMA at session 5: `(100 + 102 + 104 + 106 + 108) / 5 = 104`.
- Five-session EMA seed at session 5: `104`.
- With `alpha = 2 / (5 + 1) = 1/3`, five-session EMA at session 6: `(1/3 * 110) + (2/3 * 104) = 106`.

These figures are a formula test only. They are not observed security prices and must not be presented as market performance.

## 7. Required report outputs once data is supplied

- Source/licence manifest and immutable input hash.
- Instrument identity and exchange coverage table.
- Missing/invalid WAP and duplicate-key exception log.
- WAP-based SMA/EMA series with explicit warm-up windows.
- Screen results with every input and rule version visible.
- Sensitivity checks for lookback lengths and excluded sessions.
- A reproducibility appendix showing formula, seed, rounding and software version.
- A clear “not priceable” status wherever required data or licence rights are absent.

## 8. Current blockers

- No user-supplied market dataset was attached to this task.
- No provider agreement or public display licence is configured.
- The repository market quote table is empty.
- No live market-data fetcher or provider integration is authorised in this remediation batch.
- No empirical result, target price, ranking or investment action can be concluded.

## 9. Decision

**Methodology established; empirical research not yet run.** Supply the original Trend7 SDF/CSV or another dataset whose use is authorised, including the daily `VAvg` field and instrument/date identifiers. The next report can then calculate the requested WAP-only indicators, show exclusions and produce exact, reproducible results. Missing WAP will remain missing.

## Repository evidence

- `data/forgotten-shareholders/market-data-integration-contract.md` — provider agreement, permitted-use, provenance and quote-quality controls; explicitly states the market quote table is empty and valuation activation is blocked.
- `data/forgotten-shareholders/research/register-audits/404-provenance-gap-audit-2026-12-24.md` — first remediation audit and the 404-row gap denominator.
