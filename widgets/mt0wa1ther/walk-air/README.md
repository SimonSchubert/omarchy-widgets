# walk-air

Air quality for a walk: a semicircular gauge with the European AQI index, a short verdict on whether
to go out, and PM2.5, PM10 and NO₂ levels.

## Data and permissions

- Air quality from [Open-Meteo](https://open-meteo.com/) (`https://air-quality-api.open-meteo.com`,
  free, no API key).
- Location: `android.location` when allowed, otherwise the city from
  [ipwho.is](https://ipwho.is/) (`https://ipwho.is/`). Tap **◎ locate** to allow location or open
  location settings if it is already allowed but unavailable.
- No shell commands, no packages, no tokens, no personal data stored.

## Tile

`4x4`, English text, theme colors. Tap the tile to refresh. If the air API is unreachable the tile
says `no air data` with a **retry** button.
