# TV Remote

A theme-native remote for Apple TV in Omalauncher, powered by `pyatv` over an authenticated local on-demand WebSocket bridge (runs only while the app is open).

## Features

- **60 fps Animated Touchpad & D-Pad**: Toggle between a smooth thumb-tracking touchpad (with trailing glow, tap ripple, hold-to-select progress ring, and directional edge pulses) and a hold-to-repeat D-Pad.
- **Full Remote Controls**: Back (hold for Home), TV/Home (hold for Control Center), Play/Pause (hold for Stop), Prev/Next, ±10s skip, App Switcher, Control Center, Aerial screensaver, Channel ±, Guide, and smart Power wake/sleep.
- **Volume & Audio**: Vertical volume rocker with hold-to-repeat, mute toggle, live volume slider for AirPlay/HomePod outputs, and audio output device picker. (TV speaker volume requires HDMI-CEC enabled on your TV.)
- **Live Keyboard Input**: Automatically detects when a text field is focused on the TV, supports live typing or send-and-enter, TV text sync, backspace/clear, and one-tap clipboard paste to TV.
- **Now Playing**: Live metadata, artwork, interactive seek bar, and repeat/shuffle toggles.
- **App Launcher & Profiles**: Searchable list of installed TV apps and 1-tap profile switching.
- **In-App Discovery & Pairing**: Automatic Wi-Fi discovery (mDNS) plus manual IP probe, with built-in 4-digit PIN pairing for Companion and AirPlay. Pairing credentials stay in `~/.pyatv.conf` (0600), and the local WebSocket requires a fresh random 256-bit per-start token (`X-Auth-Token`).

## Requirements

- `uv` (declared in `requires`, installed automatically via pacman).
- On first launch, the app runs `uv venv --clear --python 3.12` and installs all pinned dependencies (`--no-deps`) into `~/.local/share/omalauncher-tv-remote/.venv`.
