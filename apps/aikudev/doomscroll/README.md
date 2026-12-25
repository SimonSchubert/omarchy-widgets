# Doomscroll

iOS-style background scroll tracker app for Omalauncher (`v2.0.0`) with an animated launch splash screen, theme palettes (**Obsidian**, **System**, **Phosphor**, **Vapor**, **Paper**), **OLED Black** mode, font switching (**Sans**, **Serif**, **Mono**), background patterns, smart limit notifications, hourly & 7-day charts, and missing-app detection.

> **Important:** Doomscroll runs in the background all day and reads the screen via the launcher's accessibility access (`omalauncher screen`). **The Google Play build of Omalauncher does not include accessibility access**, so the tracker requires the GitHub or F-Droid build with *"screen lock and agents"* enabled under Settings › Permissions.

## Features
- **iOS-style UI & animated splash:** Large-title navigation headers, inset-grouped cards, custom SF-style vector icons, floating pill tab bar, animated `SwitchPill` toggles, floating toast feedback pill, and a 60fps clock-driven launch intro (tap to skip, or replay anytime from Settings).
- **Theme palettes, OLED, fonts & backgrounds:** **Obsidian** default plus **System** (launcher palette), **Phosphor**, **Vapor**, and **Paper** (light mode); optional **OLED Black** (`#000000` on dark themes); live **Sans / Serif / Mono** font switcher; and **None / Dots / Grid / Lines / Glow** procedural backgrounds.
- **Max Daily Limit (`10 – 10,000`):** Adaptive slider, quick presets (`50`, `100`, `250`, `500`, `1k`), and an inline **Custom** numeric editor (also reachable by tapping the remaining/over count inside the Summary ring).
- **Smart progress-bar notifications:** 10-segment progress bar with session count, duration, and pace; alerts at **75%**, **100%**, and **+25% / +50% / +100%** over limit (re-armed automatically when raising the limit or resetting today), plus optional live nudges and a **Preview Notification › Test** button.
- **Summary / Trends / Settings:** Activity ring with daily streak badge, Swipes vs Feed split bar, hourly and 7-day charts with auto-placed `Limit` label and one-tap summary **Copy**, missing-app detection (`Not installed` badge + package picker for clones/mods), two-step safe remove/reset, collapsible Diagnostics, and a **Dev** card linking to [github.com/aikudev](https://github.com/aikudev).
- **Battery-aware self-contained tracker (`v2.0.0`):** Embedded plain-text Python script installed atomically to `~/.local/state/doomscroll/tracker.py`. Compares the full script text on every action and automatically restarts the running daemon when updated. Backs off to **60s** checks while locked or screen off, **30s** when accessibility or the launcher is unavailable, and uses adaptive idle polling outside tracked apps.
- **Privacy:** On-screen text is hashed in memory only to detect viewport shifts and is never written to disk. Doomscroll always excludes itself (`dev.omalauncher`).

## Requirements
- `python` (declared in `requires`)
- GitHub or F-Droid Omalauncher build with Accessibility enabled (*Settings › Permissions › "screen lock and agents"*).
