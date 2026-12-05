# Toca-Discos Live

Direct-drive vinyl turntable widget for Omalauncher — a fork of `simple-rail/toca-discos` with tactile circular vinyl scrubbing, `fit: cover` album-art center label & sleeve-swap animation, and an optional 60 FPS circular audio spectrum.

## Credits

- **Turntable visual base & choreography:** forked/adapted from `simple-rail/toca-discos` (MIT).
- **60 FPS circular audio spectrum:** powered by **[VisBridge](https://github.com/lev333-loh/vis-bridge)** over `ws://127.0.0.1:18765`, using the same companion app and Omarchy theme sync as `lev333-loh/live-visualizer` (MIT).
- **Seek-on-release interaction pattern:** inspired by `reymarch995/now-playing` (MIT).

## Features

- **Tactile circular vinyl scrubbing:** rotate your finger around the platter (`atan2` with `±180°` wrap-around normalization and center spindle deadzone) to scrub forward or backward with haptic ticks, live tonearm movement, dimmed EQ, and a target timecode + signed delta preview (`+0:15` / `-0:10`). Sends a single `media("seek", ...)` on release followed by a short directional spin-burst / backspin and seek-lock to mask system seek latency.
- **Animated track swaps:** old vinyl slides out to the left, the new album sleeve slides in with `fit: cover` artwork, the new record pulls out onto the platter, and the tonearm lowers into the groove.
- **Optional 60 FPS circular spectrum:** connects locally to VisBridge (`ws://127.0.0.1:18765`) for 24-band FFT visuals (`Rays`, `Crown`, or `Dots`), with a built-in equalizer On/Off toggle, clear connection status banner, and optional Omarchy theme sync (`every 5m`, base `sed`/`awk`, `optional`). If VisBridge is not installed or stopped, the player works 100% natively with no errors.
- **Smart tap & zero-load idle:** tapping the bare platter when nothing is playing launches your last-used music player; while a track is loaded, the platter only scrubs or toggles play/pause (never accidentally opens the player). On pause, the platter slows down with inertia while keeping the tonearm on the groove, then stops rendering completely (`fps: 0`, no `clock` sources or `time` reads).
- **Settings (`⚙`) & localization:** English and Russian (`en` / `ru`), equalizer toggle/shape/halo/sensitivity, album art toggles (center label & deck tint), scrub rate (`20s` / `36s` / `60s` per turn), and quick buttons for the music player and VisBridge.
