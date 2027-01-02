# Spider Verse HD

An animated RGB LED dot-matrix live wallpaper for [Omalauncher](https://github.com/SimonSchubert/omalauncher) featuring 18 animated 17×17 Spider-Verse dot masks centered on pure `#000000` black.

## Highlights

- **RGB LED subpixel shader:** Renders each dot with individual R/G/B subpixel bands, subtle horizontal LED seams, and a soft outer glow that scales cleanly with screen resolution.
- **18 animated masks:** Cycles through 18 looping 480-frame dot-matrix masks, shuffling to a new random mask every 3 seconds while visible and immediately after a pause (`>0.25s`, such as waking the screen).
- **Lock-screen & OLED friendly:** Centered on true `#000000` black with generous space at the top and bottom for Android's clock, notifications, and shortcuts, working cleanly on both dark and light themes.
- **Battery saver support:** Holds completely still (`fps: 0`) when battery saver is active (`android.modes`), and includes a `#000000` fallback for devices without AGSL shader support.

## Privacy

- Wallpaper-only (`owl: 32`): no internet access, no shell commands, no external packages, and no personal data. Reads `android.modes` only.

## License

MIT
