# walk-timer

A walk timer for 10, 20, 30 or 45 minutes: a countdown ring, estimated distance at an average walking
pace, a stop button and a completion state. It posts an Android notification when the time is up.

## Data and permissions

- Uses only the local clock and saved state (`endsAt`, `length`, `done`); no network.
- Notification: uses the launcher's notification permission; if notifications are not allowed, the
  timer still switches to its `done!` state on time.
- No shell commands, no packages, no tokens, no personal data.

## Tile

`4x4` (minimum `3x4`), English text, theme colors. Tap the ring or **start** / **stop** to control
the timer; tap a preset `10`, `20`, `30` or `45` to choose the length. State survives restarts.
