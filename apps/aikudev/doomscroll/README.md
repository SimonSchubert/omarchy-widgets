# Doomscroll

iOS-style background scroll tracker app for Omalauncher (`v2.1.0`) with an animated launch splash screen, theme palettes (**Obsidian**, **System**, **Phosphor**, **Vapor**, **Paper**), **OLED Black** mode, font switching (**Sans**, **Serif**, **Mono**), background patterns, precision dial gauge & segmented LED split bars, smart limit notifications, hourly & 7-day charts, missing-app detection, and **automatic live sync with the companion Doomscroll widget**.

> **Important:** Doomscroll runs in the background all day and reads the screen via the launcher's accessibility access (`omalauncher screen`). **The Google Play build of Omalauncher does not include accessibility access**, so the tracker requires the GitHub or F-Droid build with *"screen lock and agents"* enabled under Settings › Permissions.

## What's new in v2.1.0
- **Precision `GaugeRing`:** Custom `Canvas` `214dp` dial gauge with 21 radial ticks (major ticks at `0%`, `25%`, `50%`, `75%`, `100%`), soft ambient glow halo, gradient sweep arc, and signature end-cap bead animated smoothly with `tabEase`.
- **Segmented micro-LED split bars (`SegmentedSplitBar`):** Upgraded **Summary → Activity Mix** (`Swipes vs Feed`) and **Trends → Breakdown** (`Swipes vs Feed` & `Down vs Up`) with luminous segments, top specular sheen, faint quarter ticks, and a crisp raised split divider pill.
- **Automatic companion widget sync (`~/.local/state/doomscroll/ui.json`):** Atomically shares Theme Palette, OLED Black, Font, and Background Style with the companion Doomscroll home widget (seed-safe on first open, monotonic `seq`, `● Widget synced` badge in Appearance).
- **Improved `System` theme contrast:** Uses `alpha(foreground, 0.58)` for `thAlt` so secondary bars remain distinct on monochromatic themes.
- Preserves all `v2.0.1` improvements (30-day streak counting and clearer first-run `"Start"` label).

## Features
- **iOS-style UI & animated splash:** Large-title headers, inset-grouped cards, SF-style vector icons, floating pill tab bar, animated `SwitchPill` toggles, floating toast pill, and 60fps clock-driven launch intro (tap to skip, or replay in Settings).
- **Theme palettes, OLED, fonts & backgrounds:** **Obsidian** default plus **System**, **Phosphor**, **Vapor**, and **Paper**; optional **OLED Black** (`#000000` on dark themes); live **Sans / Serif / Mono** fonts; **None / Dots / Grid / Lines / Glow** backgrounds.
- **Max Daily Limit (`10 – 10,000`):** Adaptive slider, presets (`50`, `100`, `250`, `500`, `1k`), and inline **Custom** input.
- **Smart notifications:** 10-segment progress bar with session/pace details, **75%**, **100%**, and **+25% / +50% / +100%** over-limit check-ins, optional live nudges, and **Preview Notification › Test**.
- **Summary / Trends / Settings:** Activity ring with daily streak, hourly & 7-day charts with `Limit` line and one-tap summary **Copy**, missing-app detection & package picker for clones/mods, two-step safe remove/reset, Diagnostics, and **Dev** card linking to [github.com/aikudev](https://github.com/aikudev).
- **Battery-aware self-contained tracker (`v2.0.0`):** Plain-text Python script installed atomically to `~/.local/state/doomscroll/tracker.py` with automatic update detection, 60s lock backoff, and 30s unavailable backoff.
- **Privacy:** On-screen text is hashed in memory only and never written to disk. Doomscroll always excludes itself (`dev.omalauncher`).

## Requirements
- `python` (declared in `requires`)
- GitHub or F-Droid Omalauncher build with Accessibility enabled (*Settings › Permissions › "screen lock and agents"*).
