# terminal amp

A home-screen tile for [cliamp](https://github.com/bjarneo/cliamp), the retro terminal music player.

- Shows the current track, play state, elapsed and total time, a seekable progress bar, transport controls (previous, play/pause, next), shuffle and repeat toggles, volume -/+ in dB, the Bars visualizer, SRC/VOL/EQ/SHF/RPT/SPD settings and Up next (the next two tracks).
- Tap the empty parts of the tile to expand the full cliamp interface, with a terminal key bar and a spotify shortcut (`Shift+S`).
- The tile and the expanded view share one cliamp process through tmux, so playback and controls stay in sync.

## Needs

- `tmux` (declared in `requires`)
- `cliamp` installed and on `PATH` (v3.1.0 or newer recommended; v3 provides the settings/queue API, seek, and Spotify Soloist support)
- For Spotify playback: Spotify Premium and the default librespot sign-in or Spotify Soloist (`cliamp setup spotify`)
