# Glass Controls

An iOS-style Control Center and Notifications panel for [Omalauncher](https://github.com/SimonSchubert/omalauncher) with deep dark frosted glass cards that adapt to every Omarchy theme.

## Features

- **Theme-reactive dark glass:** Deep translucent cards with subtle rim lighting, minimal sheen, and an atomic blurred wallpaper backdrop (`controls-blur-*` cache in `~/.cache/omalauncher/`) — zero milky grey haze over dark themes.
- **Glass tint picker:** Tap the top-right ring button to switch between `clear` or any active theme color (`accent`, `red`, `orange`, `yellow`, `green`, `cyan`, `blue`, `magenta`), persisted across restarts.
- **Connectivity 2×2 orb cluster:** One-tap shortcuts for Airplane, Mobile Data (or Cast when no cellular SIM is present), Wi-Fi, and Bluetooth.
- **Live Media deck:** Album art with app badge, track title/artist, progress bar with elapsed/total timestamps, optimistic favorite/like toggle, play/pause/previous/next controls, and audio output switcher. Filters out call/telecom sessions automatically.
- **2×2 Quick Tiles:** Torch (long-press for brightness slider popup), Focus / Do Not Disturb (long-press for mode picker), Auto-rotate, and Dark theme.
- **Vertical Brightness & Volume capsules:** Live brightness level (tap to open Display panel) and interactive volume slider (drag up/down or tap to set, long-press to mute).
- **Uniform utility pill row:** Sound/mute toggle (long-press for volume panel), Location, Battery Saver, Work Profile toggle (when present), and **Audio** expand toggle.
- **Expandable Audio & AirPods card:** Ring, Notification, and Alarm sliders, Bluetooth battery % request button, output switcher, and AirPods L/R/Case levels + listening mode switcher when connected.
- **Swipeable Notifications:** Horizontal swipe left (or tap `↗`) for full Notifications view, swipe-to-dismiss cards, inline replies, action chips, Snooze 1h / Unsnooze, and Clear All.

## Setup

Copy/install from the store, then pick it in `~/.config/omalauncher/style/style.toml`:

```toml
[gestures]
swipe-down = "market-panel-aikudev-glass-controls.owl"
```

## Dependencies & Privacy

- Requires `python` and `python-pillow` (for generating the blurred local wallpaper backdrop).
- Uses atomic `.tmp` + `os.replace` writes in `~/.cache/omalauncher/controls-blur-*` so images never fail to load mid-write, cleaning entries older than 1 hour.
- **No network requests**, no tokens, and no personal data leaves the phone.

## License

MIT
