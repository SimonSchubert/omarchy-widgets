# walk-weather

Weather for a walk: whether it is a good time to go out, what it feels like, the wind, a short
walking verdict and the next five hours with weather icons, temperature and rain chance.

## Data and permissions

- Current weather, hourly forecast and sunrise/sunset from
  [Open-Meteo](https://open-meteo.com/) (free, no API key, `https://api.open-meteo.com`).
- Location: `android.location` when allowed, otherwise the city from
  [ipwho.is](https://ipwho.is/) (`https://ipwho.is/`) as a coarse fallback. Tap **◎ locate** to
  allow location (or open Android's location settings if it is already allowed but unavailable).
- No shell commands, no packages, no tokens, no personal data stored or sent anywhere except the
  coordinates needed by the weather request.

## Tile

`5x4` (minimum `4x3`), English text, theme colors. Tap the tile to refresh. If the phone has no
location and the network lookup fails, the tile shows `…` placeholders instead of breaking.
