# Smoke Log

A clean, theme-adaptive daily smoke and craving tracker for [Omalauncher](https://github.com/SimonSchubert/omalauncher) featuring an animated vertical burning cigarette, radial ember glow, curling smoke wisps, and Steps-style rounded gradient bar charts.

## Highlights

- **Vertical burning cigarette chamber:** Inspired by the classic standing-cigarette layout — speckled cork filter, metallic collar band, ribbed rolled paper, ghost tube showing spent allowance, charred ash tip, smooth `radial(...)` pulsing ember bloom, and rising curling smoke wisps.
- **Full theme adaptation:** Every cigarette, ash, ember, smoke, paper, shadow, and icon color is derived from your active theme's palette (`brown`, `orange`, `yellow`, `red`, `accent`, `white`, `foreground`, `bright_foreground`, `surface`, `dark_background`) — zero hardcoded hex colors.
- **Clean gradient bar graphs:** Rounded vertical-gradient bars with specular top sheen, subtle horizontal gridlines, even exact Y-axis ticks, dashed daily cap line, floating value labels, and flat zero-day ticks.
- **Battery-smart animation:** Runs at `14 fps` while lit, drops to `6 fps` when clean/unlit, `4 fps` in battery saver mode, and pauses off-screen.
- **Craving wins & triggers:** One-tap `+1` logging, `−1` undo, `Resist` craving tracking, and quick trigger tags (`None`, `Stress`, `Coffee`, `Social`, `Break`, `Habit`).
- **Custom currency & pack price:** Choose presets (`₹`, `$`, `€`, `£`) or tap **`Custom`** to enter any symbol, and tap the price pill to enter any integer or decimal pack price (for `10` or `20` sticks per pack).

## Tile Sizes

| Size | Layout |
|---|---|
| `2x1`–`4x1` | Compact horizontal strip with count, clock timer, mini horizontal burning cigarette, `+1` (`−` when wider), and gear |
| `2x2` | Left vertical cigarette chamber with `Smoke Log`, count, timer, and stacked `🔥 +1` / `−1` pills |
| `3x2` | Left vertical cigarette chamber, `Smoke Log` + timer + gear, count, 7-day gradient bar chart, and tall `🔥 +1` over `−1` |
| `4x2` / `4x3+` | Expanded vertical chamber, remaining/over readout, taller multi-tick gradient chart, and thumb-friendly `🔥 +1` / `−1` dock |

## Full-Screen Views

Tap the tile to open the floating capsule dock (`Now` · `Calendar` · `Insights` · `⚙`):

1. **Now:** Live `TIME SINCE LAST` clock, full-width horizontal burning cigarette, `Log smoke` / `Resist` cards, trigger chips, `7-DAY` / `MONTH` pulse cards, and a vertical hairline `TODAY'S TIMELINE` with `Undo last` and 2-tap `Clear`.
2. **Calendar:** Month switcher (`‹ MMM yyyy ›`), hairline `TOTAL / AVG/D / CLEAN / IN CAP` ledger, interactive calendar grid, selected-day editor (`−1` / `+1` / `+1 Resisted` / `ZERO`), and `MONTHLY LEDGER`.
3. **Insights:** 14-day gradient bar chart with dashed cap line, `MONTH SPENT` / `SAVED` split card, vertical `WHEN YOU SMOKE (30D)` peak-hour columns, and `ALL-TIME SNAPSHOT` + trigger breakdown.
4. **Settings:** Daily allowance stepper/slider/presets, **Currency** (`₹ $ € £` + custom input), **Pack price** (`− / +` and tap-to-type custom input), **Sticks per pack** (`10` / `20`), and **Backup** (`Auto: On/Off`, `Save backup`, `Restore`).

## Privacy & Backup

- **Offline & on-device:** No internet access, no external packages (`requires { pacman: [] }`), no tokens, and no location tracking.
- **Dual persistence:** Launcher `persist` state saves every tap immediately, plus optional local JSON auto-backup at `~/.local/share/smoke-log/backup.json` (auto-restores only when `log` and `events` are completely empty).
- Past days' raw timestamps automatically archive into `log` on midnight rollover while keeping 30 days of raw timestamps in `events`.

## License

MIT
