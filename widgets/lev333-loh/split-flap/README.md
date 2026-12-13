# Solari Split-Flap Day Board

A mechanical Solari / airport-style split-flap board for Omalauncher with cascading 3D tile flips, 7 vector weather icons, live time, date, Open-Meteo weather, phone calendar events, and quick tasks — completely self-contained with zero API keys and no Linux required.

## Highlights

- **Three board modes on the tile** (`DAY` / `WX` / `TODO`):
  - **DAY**: current weather with min/max & wind, sunrise/sunset + rain chance (or today's calendar/tasks), and +3h/+6h/+9h temperature outlook.
  - **WX**: 3-day Solari departure forecast with vector weather icons, min/max temperatures, and precipitation chances.
  - **TODO**: your active tasks up top, automatically followed by upcoming phone calendar events with `dd.MM` dates.
- **Full-screen view on tap** with three tabs: **Overview** (12-hour strip, today's schedule, quick task input, and 2x2 daily metrics), **Forecast** (feels like, wind/gusts, humidity/pressure, UV/sun, 24-hour strip, and 7-day temperature range bars), and **Settings**.
- **10 handcrafted board finishes**: Theme (default, follows Omarchy), Solari Classic, Braun Light, Pixel, Amber, Walnut & Brass, Radar Green, Sakura, Nordic Slate, and Crimson Neon.
- **Adaptive & battery-friendly**: scales cleanly from `3x2` to `6x4+` and landscape; true **0 FPS idle**, **30 FPS** default flip wave (opt-in **60 FPS** toggle), and automatic **15 FPS** cap in Battery Saver.
- **Zero-setup privacy**: weather uses typed city, phone GPS (only after tapping *Use GPS*), or IP fallback via `geojs.io` (skipped whenever GPS or a manual city is active). Calendar is only read after tapping *Connect phone calendar*. Built-in English and Russian localization.

## Audio & Credits

- `sfxFlap` is an **original 32 ms synthesized mechanical click** (16-bit 22050 Hz mono PCM WAV) generated mathematically in Python from exponentially decaying white noise and dual sine resonances (1650 Hz, 340 Hz, 2100 Hz). No third-party audio samples are used; MIT licensed.
