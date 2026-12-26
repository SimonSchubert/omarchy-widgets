# walk-snack

Three nearest places to grab a snack during a walk: cafes, fast food, bakeries, ice cream and
pubs from OpenStreetMap, sorted by walking distance, with an estimated walking time. Tap a place to
open it in the maps app with a `geo:` link.

## Data and permissions

- Places from [OpenStreetMap](https://www.openstreetmap.org/) via Overpass API
  (`https://overpass-api.de`, with `https://lz4.overpass-api.de` and
  `https://maps.mail.ru/osm/tools/overpass` as fallbacks within 1500 m). No API key.
- Location: `android.location` when allowed, otherwise the city from
  [ipwho.is](https://ipwho.is/) as a coarse fallback (distances are then from the city centre; tap
  **◎ locate** to refine). Tap **◎ locate** to allow location or open location settings if it is
  already allowed but unavailable.
- No shell commands, no packages, no tokens, no personal data stored.

## Tile

`4x4`, English text, theme colors. Tap a place to open maps; tap elsewhere or **retry** to refresh.
If all Overpass mirrors fail, the tile says `map didn't answer` with a retry button.
