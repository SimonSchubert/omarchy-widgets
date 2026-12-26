# walk-sunset

A walking countdown to sunset (or sunrise), with a drawn sun arc over the horizon, golden hour
highlight, and today's sunrise and sunset times. At night the card shows stars and a moon. A slow
animation keeps the sun glow alive; it drops to 3 fps with battery saver on.

## Data and permissions

- Sunrise and sunset from [Open-Meteo](https://open-meteo.com/) (`https://api.open-meteo.com`,
  free, no API key).
- Location: `android.location` when allowed, otherwise the city from
  [ipwho.is](https://ipwho.is/) (`https://ipwho.is/`). Tap **◎ locate** to allow location or open
  location settings if it is already allowed but unavailable.
- No shell commands, no packages, no tokens, no personal data stored.

## Tile

`4x4` (minimum `3x4`), English text, theme colors. Tap the tile to refresh.
