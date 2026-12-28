# OmaTime Companion

Omalauncher companion widget for the [OmaTime](https://github.com/b1ue/OmaTime) Pebble Time 2 watchface.

## Features

- Live Pebble Time 2 telemetry (battery, charging state, steps, heart rate, active workspace)
- Dynamic Omarchy theme palette preview & sync
- Bridges Android-only widget data (media playback, next alarm, notifications, DND/battery saver, AirPods) to the watch's Omalauncher complication rows
- Push 32-character live notes to the watch's Scout workspace and override the custom Omalauncher complication slot
- Start, restart, stop, and view logs for the embedded loopback helper (`127.0.0.1:17421`)
- One-tap **Open Pebble** button (automatically detects Pebble, Cobble, or Gadgetbridge)
- Responsive portrait and landscape layouts for both the home-screen tile and full-screen view

## Setup

1. Install the [OmaTime 0.4.1 watchface (.pbw)](https://github.com/b1ue/OmaTime/releases/download/v0.4.1/OmaTime-0.4.1.pbw) in the Pebble app. Enable **Follow Omalauncher** and allow Local Network in OmaTime settings.
2. Open the companion widget and tap **Start Bridge**. The widget includes helper 3.1.0 and starts it when you tap **Start Bridge** or **Restart Bridge**. After a phone reboot, tap **Start Bridge** again. Use **Stop** to end the background helper.
3. To display health readings in the companion, enable **Share steps and pulse with Omalauncher** in OmaTime settings. The helper holds those readings in memory until they expire or sharing is turned off.

If a bridge is already running outside the widget, the companion uses it. Stop that bridge where you started it before switching to the embedded one.

The helper source is readable in [widget.owl](widget.owl). It is based on [OmaTime helper 3.1.0](https://github.com/b1ue/OmaTime/blob/v0.4.1/bridge/omatime.py).
