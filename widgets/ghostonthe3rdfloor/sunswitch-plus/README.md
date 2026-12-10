# sunswitch-plus

A fork of [sunswitch](../../salmun-nister/sunswitch/widget.owl) by
[salmun-nister](https://github.com/salmun-nister), used under its MIT license.
Big thanks to the original author for the design and the offline NOAA solar
math; sunswitch-plus keeps it and makes the switching itself trustworthy.

The theme follows the sun (sunrise and sunset computed on the phone, fully
offline, from the timezone's reference coordinates or typed ones) or two
clock times you set, and a switch just edits
`~/.config/omalauncher/style/style.toml` the way the launcher's Style menu
does, so nothing is cached, fetched, or raced.

## What's different from sunswitch

- A fired switch verifies that `style.toml` really took the new theme. A failed
  write (Linux not up, a file that won't go through, the theme name not loaded
  yet) is reported on the tile and in `.errors/` instead of silently skipped.
- An event that fires before its theme name is known stays armed and is retried
  once the names load; a string of events missed while the launcher was down
  collapses to the last one, which is the only one that still decides the
  theme, and fires as soon as the widget is back.
- A switch missed for any reason is corrected when home is next live, on by
  default and switchable off with the **missed switches** button in the screen.
- The planning horizon follows the armed and fired times instead of the clock
  source, which stops while the page is off screen, so switches keep arming for
  days without the tile ever being looked at.
- Lighter on resources: the theme accent is re-read on theme changes instead of
  every ten seconds, the theme list every half hour, one apply command serves
  the trigger, the retries, and the **apply** button, and a thin polar horizon
  can no longer stall the queue refills.

## What the widget runs

All commands are local, no network:

- reads the phone's timezone reference coordinates from tzdata's zone tables,
  the installed Omarchy theme list, and `style.toml` and the applied theme's
  accent color;
- writes `style.toml` (top-level `theme =`, the way the Style menu does, and
  dropping a background the new theme doesn't have) when a switch fires or you
  tap apply;
- writes `/sdcard/Documents/wallpaper-accent.txt` with the applied theme's
  accent hex, for wallpaper scripts that tint from the theme.

Packages: `gawk` and `tzdata` (bash, sed and coreutils are base).
