# moon phase

The moon as it is now, drawn from its real position: how much of it is lit and which limb, its
phase name and age, and the day of the next full moon. Tap the tile for the full screen: the moon
large, when it rises, sets and turns today, how high and where it is now, the next four quarters,
a month of illuminated fraction, and a 12/24-hour switch for the times.

The times are for where the phone is. The command reads the phone's approximate location (through
`omalauncher location`; the screen asks for it with a tap where the launcher hasn't been allowed
it yet) and computes the moon's place with [astral](https://pypi.org/project/astral/), so the phase
and the quarters are within a minute or two of published tables, and rise and set within a few
minutes. Without a location the tile still shows the phase.

It installs `python` and `python-astral` from the Arch repositories and runs one Python command
every ten minutes, which takes about a third of a second.
