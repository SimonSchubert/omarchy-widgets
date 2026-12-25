# Doomscroll

Self-contained background scroll tracker app for Omalauncher with 4 built-in custom themes (**Obsidian**, **Phosphor**, **Vapor**, **Paper**), hourly and 7-day charts, live milestone nudge alerts, and missing-app detection.

> **Important:** Doomscroll runs in the background all day and reads the screen via the launcher's accessibility access (`omalauncher screen`). **The Google Play build of Omalauncher does not include accessibility access**, so the tracker requires the GitHub or F-Droid build with *"screen lock and agents"* enabled under Settings › Permissions.

## Features
- **Custom themes:** Independent of the launcher's Omarchy theme, switchable live in **Settings** (`Obsidian`, `Phosphor`, `Vapor`, `Paper`).
- **Today / Trends / Settings tabs:** Daily limit ring with remaining/over count, session duration & pace KPIs, Swipes vs Feed split bar with next-nudge readout, sorted per-app share breakdown, hourly activity chart with peak-hour marker, 7-day chart with `UNDER LIMIT` streak & dashed `CAP` line, and collapsible Diagnostics.
- **Missing-app detection:** Flags tracked packages that aren't installed and opens the package picker directly to pick a replacement (works with cloned/modded apps).
- **Battery-aware self-contained tracker (`v1.1.0`):** Embedded plain-text Python script installed atomically to `~/.local/state/doomscroll/tracker.py`. Compares the full script text on every action and automatically restarts the running daemon when updated. Backs off to **60s** checks while the phone is locked or the screen is off, **30s** when accessibility or the launcher is unavailable, and uses adaptive idle polling when outside tracked apps.
- **Privacy:** On-screen text is hashed in memory only to detect viewport shifts and is never written to disk. Doomscroll always excludes itself (`dev.omalauncher`).

## Requirements
- `python` (declared in `requires`)
- GitHub or F-Droid Omalauncher build with Accessibility enabled (*Settings › Permissions › "screen lock and agents"*).
