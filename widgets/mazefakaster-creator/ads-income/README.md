# ads income

A tile and a screen for the income statistics of the Yandex Advertising Network (RSYA) from
`partner.yandex.ru`: money made today and the change against yesterday, the running month against the
same span of the previous month, a forecast for the month, CTR, clicks and impressions, and a
seven-day bar chart that switches between income, clicks and impressions.

The screen shows 7, 30 or 90 days, any month (paged with ‹ ›) or the calendar year, with totals, a row
per day or per month, and CTR. Days are counted in Moscow time, as Yandex does.

The text people read is in `strings`, with an English and a Russian set.

## Setup

The widget needs an OAuth token for the statistics API, entered once in the tile's input:

1. Open `partner.yandex.ru` under the account that owns the site, click the **API** icon and choose
   **Get an OAuth token for the statistics API**.
2. Paste the token into the tile. It is kept in a `secret` state, so it survives restarts and stays
   encrypted on the phone. **sign out** on the screen forgets it.

That is the whole setup: the widget reads the account the token belongs to. It uses the launcher's own
`http` sources, so it installs no packages and runs no programs.

## Release notes

### v1.2 — 2026-12-13

- Called "ads income", a neutral name instead of the company's.

### v1.1 — 2026-12-13

- First version: tile with today's income, the month against the same span of the previous month,
  a forecast, CTR, clicks, impressions and a seven-day chart of income, clicks or impressions.
- Screen with 7, 30, 90 days, a paged month or the calendar year; totals, per-day or per-month rows and CTR.
- Day boundaries and requests are in Moscow time, so nightly figures don't drift by a day.
- The token lives in a `secret` state, entered once on the tile.