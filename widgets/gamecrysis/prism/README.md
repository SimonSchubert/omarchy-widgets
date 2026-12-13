# Prism

A live spectrum visualizer for omalauncher: 20 palettes, 6 styles (bars, segments, dots, wave, ribbon, radial), 4 backdrops, 10 presets, peak hold, a dB grid, glow, pixel mode and a settings screen. It scales to any tile size.

## What it needs

- **VisBridge** (`dev.visbridge`), the companion app that streams the audio spectrum over a local WebSocket (`ws://127.0.0.1:18765`). Get it from https://github.com/lev333-loh/vis-bridge/releases.
- No Linux packages: the widget runs no shell commands, so it has no `requires`.

Without VisBridge the widget still runs and draws its idle wave or the demo mode; the tile says "VisBridge isn't installed" and offers a button to download it. With it installed, "Open VisBridge" opens the app.

Tap the tile to open the settings screen.

## Credits

The settings screen and the VisBridge hookup build on [live-visualizer](../../lev333-loh/live-visualizer/) by lev333-loh (MIT), who also makes VisBridge.
