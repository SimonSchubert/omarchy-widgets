# Cozy Christmas

A warm pixel-art Christmas living room live wallpaper for [Omalauncher](https://github.com/SimonSchubert/omalauncher), seamlessly extended into a full-screen portrait scene (`135×293`) with live AGSL animation across every corner of the room.

## Highlights

- **Full-screen pixel-art room:** Seamlessly extends the scene upward with a dark timber ceiling and pine boughs (leaving calm, dark space at the top for the lock-screen clock) and downward with a completed oval rug and perspective floorboards.
- **Roaring pixel fireplace & dynamic firelight:** Multi-tongue pixel flames, charred burning logs, pulsing ember bed, rising golden sparks, glowing hearth ash strip, and flickering bounce light across the bricks, floor, rug, stockings, presents, and cat.
- **Snowy window view:** Twinkling stars, drifting night clouds, soft moonlight halo, flickering cabin window, rising chimney smoke, and multi-layer falling snow rendered strictly behind the window mullions and TV rabbit-ear antennas with subtle tilt parallax (`android.motion`).
- **Retro CRT TV:** Cycles through four holiday broadcasts (warm red-and-gold retro graphic, snowy night with Santa's sleigh, candy-striped tree, and vintage amber Yule wave) with scanlines, glass vignette, live bounce light on the bezel and VHS stand, and blinking TV/VCR indicator LEDs.
- **Living orange tabby cat:** 12-frame pixel sprite sheet choreographed on a 24-second cycle — breathing, blinking, twitching ears, curling its tail, looking around, and napping with floating pixel `z`/`Z` glyphs, lit by warm firelight on its flank.
- **Festive room details:** Twinkling string, tree, wreath, and garland lights with a warm string chase, golden tree-topper star cross-rays, shimmering tinsel wave, independent flickering mantle candles with radial halos, steaming red cocoa mug, and sparse drifting dust motes.
- **Battery & Android < 13 friendly:** Holds completely still at `0 fps` when battery saver is enabled (`fps: modes.saver ? 0 : 20`) and includes a matching `fallback` color (`#140b08`) for devices without AGSL shader support.

## Privacy

- Wallpaper-only (`owl: 32`): no internet access, no shell commands, no external packages, and no personal data. Reads only `android.modes` (for battery saver) and `android.motion` (for gentle snow parallax).

## License

MIT
