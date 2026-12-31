# Apple TV Remote

A full-featured, theme-native Apple TV remote app for Omalauncher powered by `pyatv` over a local on-demand WebSocket bridge (runs only while the app is open).

## Features

- **60 fps Animated Touchpad & D-Pad**: Toggle between a smooth thumb-tracking touchpad (with trailing glow, tap ripple, hold-to-select ring, and directional swipe edge pulses) and a hold-to-repeat D-Pad.
- **Full Remote Controls**: Back (hold for Home), TV/Home (hold for Control Center), Play/Pause (hold for Stop), Prev/Next, ±10s skip, App Switcher, Control Center, Aerial screensaver, Channel ±, Guide, and smart Power Wake/Sleep.
- **Volume & Audio**: Vertical volume rocker with hold-to-repeat, mute toggle, live volume slider for AirPlay/HomePod outputs, and audio output device picker. (TV speaker volume requires HDMI-CEC enabled on your TV.)
- **Live Keyboard Input**: Automatically detects when a text field is focused on Apple TV, supports live typing or send-and-enter, TV text sync, backspace/clear, and one-tap clipboard paste to TV.
- **Now Playing**: Live metadata, album/show artwork, interactive seek bar, and repeat/shuffle toggles.
- **App Launcher & Profiles**: Searchable list of installed Apple TV apps and 1-tap user profile switching.
- **In-App Discovery & Pairing**: Automatic Wi-Fi discovery (mDNS) plus manual IP probe, with built-in 4-digit PIN pairing for both Companion and AirPlay protocols. Pairing credentials are stored locally in `~/.pyatv.conf` (0600).

## Requirements

- `uv` (declared in `requires`, installed automatically via pacman).
- On first launch, the app creates an isolated Python 3.12 virtualenv in `~/.local/share/omalauncher-apple-tv-remote/.venv` with `pyatv==0.18.0` and `srptools<2.0`.
