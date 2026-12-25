# My Cat

A cozy animated Christmas pixel-snow-land live wallpaper for [Omalauncher](https://github.com/SimonSchubert/omalauncher) featuring flowing northern lights, twinkling stars, a crescent moon, a shooting star, snowy pixel mountain ridges, a glowing log cabin, a decorated Christmas tree with gifts, a cheerful snowman, and a wandering Santa-hat pixel cat.

## Highlights

- **Living pixel cat:** Walks, sits, blinks, bleps, licks, loafs, sleeps late at night with floating `Zzz`, and dances with music notes while audio plays.
- **Smooth, low-lag rendering:** Static landscape layers and the snowman body are cached once (zero per-frame redraw when idle), the GPU aurora shader culls hidden pixels behind the snow clearing, and cat glide, chimney smoke, and snowfall use sub-pixel motion at `24 fps` (`0 fps` with battery saver on).
- **Smooth radial glows:** Soft `radial(...)` blooms around the cabin window, lamppost, and Christmas star (which glows brighter with rising sparks while charging).
- **Dynamic sky & tilt:** Parallax mountain ridges follow phone tilt (`android.motion`), aurora intensifies at night, and shooting stars cross the upper sky periodically.
- **Battery & Android < 13 friendly:** Holds completely still when battery saver is enabled and includes a matching `fallback` color for devices without AGSL shader support.

## Privacy

- Wallpaper-only (`owl: 32`): no internet access, no shell commands, no external packages, and no personal data. Reads `clock`, `android.modes`, `android.motion`, `android.battery`, and `android.media` (`playing` only).

## License

MIT
