# walk-compass

A walking compass: a live dial that turns as you turn, the current heading in degrees and a
direction name. Tap the tile to spin a random walking direction; a marker appears on the dial and the
tile tells you when you are on track.

## Data and permissions

- Compass from `android.compass` (phone sensors, no permission); works on phones with a compass and
  says so when there is none.
- Only the picked challenge bearing (`target`) is saved in the widget state; no network, no shell
  commands, no packages, no tokens, no personal data.

## Tile

`4x4` (minimum `3x3`), English text, theme colors. Tap anywhere on the tile to pick a new random
direction challenge.
