# Live Visualizer

60 FPS real-time 24-band audio spectrum visualizer for Omalauncher.

## How it works

Because Android does not expose raw PCM audio streams through `NotificationListenerService`, this widget pairs with the open-source companion app **[VisBridge](https://github.com/lev333-loh/vis-bridge)** (Apache/MIT-friendly Kotlin service) running locally on the phone:

- **VisBridge** captures FFT spectrum metadata (`Visualizer(0)` or `AudioPlaybackCapture` fallback) and broadcasts 24 normalized frequency bands (`[0.0..1.0]`) over `ws://127.0.0.1:18765`.
- The widget renders the spectrum smoothly at 60 FPS (`every frame` fast attack / smooth release) and automatically syncs your active **Omarchy** theme colors back to VisBridge.
- Includes `en`, `ru`, `uk`, and `zh` translations, plus an optional fallback wave when the bridge is not running.
