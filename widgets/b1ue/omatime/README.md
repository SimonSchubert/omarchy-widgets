# OmaTime Companion

Omalauncher companion widget for the [OmaTime](https://github.com/b1ue/OmaTime) Pebble Time 2 watchface.

## Features

- Live Pebble Time 2 telemetry (battery, charging state, steps, heart rate, active workspace)
- Dynamic Omarchy theme palette preview & sync
- Bridges Android-only widget data (media playback, next alarm, notifications, DND/battery saver, AirPods) to the watch's Omalauncher complication rows
- Push 32-character live notes to the watch's Scout workspace and override the custom Omalauncher complication slot
- Start, restart, stop, and view logs for the local loopback helper (`127.0.0.1:17421`), with automatic restart on Omalauncher launch (respecting manual Stop)
- One-tap **Open Pebble** button (automatically detects Pebble, Cobble, or Gadgetbridge)
- Responsive portrait and landscape layouts for both the home-screen tile and full-screen view

## Setup

1. Install the [OmaTime watchface (.pbw)](https://github.com/b1ue/OmaTime/raw/main/OmaTime-0.4.0.pbw) via the Pebble app and enable **Follow Omalauncher** in its settings.
2. Save [`omatime.py`](https://raw.githubusercontent.com/b1ue/OmaTime/main/omatime.py) to `~/Downloads/omatime.py` or `~/.local/share/omatime/omatime.py`.
3. Tap the widget to start the bridge or open the Pebble app.
