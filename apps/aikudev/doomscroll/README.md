# Doomscroll

Self-contained scroll tracker app for Omalauncher with 4 built-in custom themes (**Obsidian**, **Phosphor**, **Vapor**, **Paper**), hourly and 7-day charts, live milestone nudge alerts, and missing-app detection.

## Features
- **Custom themes:** Independent of the launcher's Omarchy theme, switchable live in **Settings**.
- **Today / Trends / Settings tabs:** Daily limit ring, remaining count, session & pace metrics, Swipes vs Feed proportion bar, sorted per-app breakdown, hourly chart with current-hour marker, and 7-day chart with dashed `CAP` line.
- **Missing-app detection:** Flags tracked packages that aren't installed and opens the package picker directly to pick a replacement (works with cloned/modded apps).
- **Self-contained Python tracker:** Installed to `~/.local/state/doomscroll/tracker.py` on first action with adaptive idle backoff, `mtime`-cached config reads, race-free atomic JSON writes, and non-blocking `omalauncher notify` nudges (`Off` / `5` / `10` / `20` scrolls).
- **Privacy:** On-screen text is hashed in memory only to detect viewport shifts and is never written to disk. Doomscroll always excludes itself (`dev.omalauncher`).

## Requirements
- `python` (declared in `requires`)
- Accessibility permission enabled under launcher Settings › Permissions › *"screen lock and agents"* so `omalauncher screen` can detect scroll events.
