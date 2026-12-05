# Reel Deck

Original Hi-Fi studio reel-to-reel tape deck media widget (`RT-707`) for Omalauncher with realistic tape transfer, tactile circular reel scrubbing, dual analog VU meters, and optional 60 FPS **[VisBridge](https://github.com/lev333-loh/vis-bridge)** spectrum meters.

## Features

- **Realistic reel-to-reel mechanics:** perforated 3-spoke NAB reels with constant-area magnetic tape transfer (left supply pack shrinks as the right take-up pack grows, rotating with realistic angular speed ratios), flexing tension rollers, capstan & animated pinch roller, and a vertical reel-drop & tape-thread animation on track changes.
- **Tactile circular scrubbing:** spin **either** reel with a finger to scrub smoothly across the track (`20s` / `36s` / `60s` per turn), with synchronized dual-reel rotation, haptic ticks, live `position / duration ±delta` readout, single `media("seek", ...)` on release, directional `FFWD`/`REW` spin-burst, and seek-lock buffering protection.
- **Tap controls:** tap either reel to Play/Pause while a track is loaded, or tap an empty reel to open your last-used player; adaptive studio transport keys (`❮❮`, `Ⅱ/▶`, `❯❯`) match the selected chassis finish with a recessed mint-green PLAY LED.
- **9 studio combinations:** 3 chassis finishes (`Graphite`, `Aluminum`, `Theme`) × 3 reel finishes (`Silver`, `Black`, `Gold`), toggleable headblock album art (`fit: cover`), and toggleable warm VU-meter backlight.
- **Optional 60 FPS VisBridge integration (off by default):** works 100% natively without VisBridge, displaying a retro 4-digit tape counter in the center window. Enable **Equalizer** in the `⚙` settings screen to connect to **[VisBridge](https://github.com/lev333-loh/vis-bridge)** (`ws://127.0.0.1:18765`) for live 60 FPS VU needles and center VFD spectrum (`VU + Bars`, `VU + Dots`, or `VU Only`) with a 50–200% sensitivity slider and optional `sed`/`awk` Omarchy theme sync.
- **Zero-load idle & localization:** drops to `fps: 0` when nothing is animating (no `clock` sources or `time` references), with English (`en`) and Russian (`ru`) UI strings.
