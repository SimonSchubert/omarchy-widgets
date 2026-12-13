# RSYA income

A tile and a screen for the income statistics of Yandex Advertising Network (RSYA) from
`partner.yandex.ru`: money made today and the change against yesterday, the running month total
against the same span of the previous month, a forecast for the month, CTR, clicks and impressions,
and a seven-day bar chart that switches between income, clicks and impressions.

The screen shows 7, 30 or 90 days, any month (paged with ‹ ›) or the calendar year, with totals, per-day
or per-month rows and CTR. Days are counted in Moscow time, as Yandex does.

## Setup

The widget needs an OAuth token for the statistics API, entered once in the tile's input:

1. Open `partner.yandex.ru` under the account that owns the site, click the **API** icon and choose
   **Получить OAuth-токен для API статистики**.
2. Paste the token into the tile. It is kept in a `secret` state, so it survives restarts and is
   stored encrypted by the launcher. **выйти** on the screen forgets it.

Nothing else is configured: the widget reads the account the token belongs to.

## Release notes

### v1.1 — 2026-12-13

- First version: tile with today's income, month total versus the same span of the previous month,
  forecast, CTR, clicks, impressions and a seven-day chart of income, clicks or impressions.
- Screen with 7, 30, 90 days, a paged month or the calendar year; totals, daily or monthly rows and CTR.
- Day boundaries and requests are in Moscow time, so nightly figures don't drift by a day.
- The token lives in a `secret` state, entered once on the tile.

The interface text is in Russian.