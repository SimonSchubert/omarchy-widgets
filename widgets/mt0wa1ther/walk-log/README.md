# walk-log

A small walking diary for the week: a progress ring toward a weekly goal, a streak and total count,
and a Monday-to-Sunday strip where you tap a day to log a walk. The weekly goal cycles through
3, 5 and 7 by tapping it; all data is saved on the phone.

## Data and permissions

- Uses only the local clock and saved state (`walks`, `goal`); no network.
- Day keys are computed from local noon, so a daylight-saving change does not move a day to another
  date.
- No shell commands, no packages, no tokens, no personal data leaves the phone.

## Tile

`5x4` (minimum `4x4`), English text, theme colors. Tap today or any past day this week to log or
unlog a walk; future days are disabled. Tap **goal N ›** to change the weekly goal.
