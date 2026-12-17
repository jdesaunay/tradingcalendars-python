# Changelog

Installs as `tradingcalendars-client`, imports as `tradingcalendars`.

## 0.3.0 (2026-11-23)

- Added `fx_value_date` and `fx_value_date_details`: FX spot (T+2, T+1 for USD/CAD,
  USD/TRY and USD/PHP) and tom value dates with the market conventions (each currency's
  own business days, the USD rule, crosses through USD).

## 0.2.0 (2026-11-07)

Never tagged in git: there is no `v0.2.0` tag; the release on PyPI is the record.

- Added `adjust_date` and `adjust_date_details`: move a date to a business day with a
  business day convention.
- Added `schedule` and `schedule_details`: adjusted cash-flow schedules (stubs, end of
  month, payment and fixing lags).

## 0.1.0 (2026-11-05)

- First release: business days (`is_business_day`, `add_business_days`,
  `business_days_between`), holidays with half days and early closes (`holidays`,
  `closure_dates`), weekends, calendar lists and live market status.
- Published on PyPI as `tradingcalendars-client` (the import name stays `tradingcalendars`).
