# Doomscroll Widget

Compact home-screen companion widget for the [Doomscroll](../../../apps/aikudev/doomscroll/) app (`v2.1.0+`). Reads live stats (`~/.local/state/doomscroll/stats.json`), tracker status (`tracker.py status`), and **automatically follows the app's appearance** (`~/.local/state/doomscroll/ui.json` — Theme Palette, OLED Black, Font, and Background Style) with zero duplicate theme controls.

## Features
- **Live progress & telemetry:** Custom `Canvas` `GaugeRing` with radial dial ticks, gradient glow halo, and end-cap bead; luminous segmented micro-LED `MixBar` splitting **Swipes vs Feed** with a raised divider pill and quarter ticks.
- **Auto-synced app theme:** Follows Doomscroll's **Obsidian**, **System**, **Phosphor**, **Vapor**, or **Paper** theme, **OLED Black**, **Sans / Serif / Mono** typography, and **None / Dots / Grid / Lines / Glow** backgrounds automatically. (Defaults to **Obsidian** + **Sans** + **Dots** until the app writes `ui.json`.)
- **All 9 responsive layouts (`1×1` – `4×3+`):**
  - `1×1`: Dial gauge, today's count, `% · hours`, live status dot.
  - `2×1` / `3×1` / `4×1`: Horizontal strip with ring, count/limit, `time · pace`, Pause/Play; `3×1` adds segmented Swipes/Feed card; `4×1` adds status pill, peak hour, `↓`/`↑` arrows, and 24-hour bars.
  - `2×2`: Status header, centered dial gauge, `Time | Pace | Sw/Fd` card, segmented bar, `↓`/`↑` arrows, and yesterday delta (`% yd`).
  - `2×3`: Stacked compact cockpit with `last event`, hero ring + delta card, `Time | Session | Pace`, Swipes/Feed + direction, `HOURLY` peak chart, top 2 apps with icons, and 7-day limit dots + average.
  - `3×2` / `4×2` / `4×3+`: Side-by-side hero ring card (`-49% yd` badge) + 3 flush stacked inset cards; `3+` rows add `TOP APPS` (up to 3 apps with icons, time & bars) and `7 DAYS` (`under limit` count, dots, avg & goal).
- **Quick controls:** Tap the tile to open the Doomscroll app (`android.drawer` lookup); tap Pause/Play to run `tracker.py start`/`stop` (`sh()`-escaped, auto-refreshes); tap **`•••`** for the full breakdown & tracker snapshot sheet.

## Requirements
- `python` (declared in `requires`)
- Companion **Doomscroll** app installed (for accessibility scroll tracking and theme/limit configuration).
