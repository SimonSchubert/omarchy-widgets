# OMADULO

Full-screen OWL 32 home face for **Omalauncher** (Android) and **Omarchy** (Linux): an interactive modulo multiplication lab (`i -> (i * k) mod N`), String Art fabrication workshop, real-time animation studio, and visual collection.

Source repository (full modular sources, tests, and build script):
https://github.com/bordenavefab-commits/omadulo

## Features

- **Laboratory**: interactive `N` (`3..3800`) and `k` (up to 2 decimals, no silent rounding), floating numeric keypad, smooth hold-to-step controls, zoom/pan/recenter, toggleable point numbering (`NUM ON/OFF`), full Appearance panel (color wheel, RGB, 8 custom slots, 5 color modes including Rainbow and B&W), verified SVG/PNG exports, and bookmarks.
- **Animations**: two-tab studio (**Editor** & **Player**) with single-axis (`k` or `N`) transitions, live preview, 30 FPS playback, sequence chaining, and smooth 24 FPS H.264 MP4 export via `ffmpeg`.
- **String Art**: hollow ring workshop with full-width laser notches (`0.1 mm` steps) or midpoint nail markers, step-by-step construction guide with color-coded thread swatches, auto-saved projects, and 1:1 mm **Laser SVG** + **200 DPI Paper Template PNG** exports.
- **Collection**: 3 categories (Figures, String Art projects, Animations) with real cached PNG thumbnails.
- **9 languages**: English (default), French, German, Spanish, Italian, Russian, Chinese, Korean, Japanese (including localized export error messages).
- **Dynamic themes**: follows Omalauncher & Omarchy native theme tokens.

## About the embedded bundle

`face.owl` is generated from the source repository with `scripts/build_store_face.py`. To make one-click Store installation self-contained (with no external downloads), it embeds the 5 Python helper scripts (`src/render/export_i18n.py`, `src/render/export_figure.py`, `src/render/export_string_art.py`, `src/render/export_animation.py`, `src/render/thumb_cache.py`) and `src/i18n/translations.json` as an XZ-compressed, SHA-256-verified JSON bundle extracted once into `~/.local/share/omadulo`.
