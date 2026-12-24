# Steps Counter

A clean, size-adaptive, theme-adaptive daily step counter widget for [Omalauncher](https://github.com/SimonSchubert/omalauncher) using pure vector UI (no pixel sprites, no idle animation loop).

## Highlights

- **Realtime step counting:** Reads Android's low-power hardware step counter (`android.steps`, `owl: 33`) with 15-second clock updates, live status indicator (`Live · just now`), midnight rollover archiving, and manual step adjustments.
- **Per-hour `Today` tracking:** Persists real-time step deltas into hourly buckets so the `Today` graph splits your day into live 2-hour (`4x2+`) or 3-hour (`3x2`) bars.
- **Total & average across every period:** Shows both **Total** and **Avg/day** on **Weekly**, **Monthly**, and **Yearly** views, with accurate denominators calculated from actual tracked days since tracking began.
- **Calories & distance:** Displays `kcal` and distance (`km`/`mi`) directly beside the goal ring on `3x2`, and adds period goal counts plus active time on `4x2+`.
- **Clean, minimal graphs:** Dynamic scaling with tight headroom, crisp exact Y-axis tick intervals, subtle gridlines, floating value labels, and rounded vertical-gradient bars with zero background track shadows.

## Tile Sizes

| Size | Layout |
|---|---|
| `2x1`–`4x1` | Compact horizontal bar with progress ring, live step count, goal/distance/kcal (width-adaptive), mini weekly bars (`4x1`), and corner settings button |
| `2x2` | Square card with open-bottom goal arc, step count, distance/streak/kcal, and 7 mini weekly bars |
| `3x2` | Shows **`Today \| Weekly \| Monthly`** (automatically hides `Yearly`), Total & Avg, `kcal` & distance beside the ring, and tall clean bar graph |
| `4x2` | Shows all 4 tabs (**`Today \| Weekly \| Monthly \| Yearly`**), period goal counts, distance, calories, active time inside the ring, and wider bar graph |
| `4x3+` | Tall view with expanded chart height, multi-step Y-axis gridlines, and floating bar values |

If you select **Yearly** while stretched to 4+ columns and later resize back to `3x2`, the widget automatically falls back to **Weekly**.

## Full-Screen Steps Pages

Tap the tile (or the corner gear icon) to open the full-screen view:

1. **Day:** Large open-bottom progress arc with walking silhouette, remaining steps/goal, milestone shield (`START`, `2K`, `5K`, `10K`, `15K`), 3 mini rings (`kcal`, `km`/`mi`, active time), smooth glowing 7-day area trend curve with target line, quick `-500 / +500 / +1,000 / +2,500` controls, and live sensor status.
2. **Week:** Weekly average, total steps, goals hit, rounded gradient `Mon–Sun` bar chart with dashed target line, and tappable daily breakdown rows.
3. **Month:** Month switcher (`< MMM yyyy >`), `TOTAL / AVG / HITS / BEST` stats, color-coded calendar grid (`M–S`), selected-day editor (`-500 / +500 / +1,000 / ZERO` + exact step input), and recent activity list.
4. **Goals (Settings):** Simplified calm layout featuring a hero Daily Goal card (`−` / slider / `+` and `5K / 8K / 10K / 12K` presets with live distance/kcal/time estimates), **Units** (`km`/`mi`), **Streak goal** (`50% / 80% / 100%`), and a collapsible **More settings** section containing exact custom goal input, stride length, body weight, step sensor status, auto-backup toggle, Save/Restore, and 2-tap Reset.

## Permissions, Privacy & Backup

- Uses `android.steps` only — **no internet access**, no external packages, no tokens, and no location tracking.
- Step counts stay strictly on-device and persist across restarts.
- Optional local JSON auto-backup saves to `~/.local/share/steps-log/backup.json` (using `mkdir`, `printf`, and `sh()`-escaped JSON; backward-compatible with older backup files).
- **Note:** Android's step counter batches updates while other apps are open and delivers them to the widget within ~10 seconds once home is visible.

## License

MIT
