# canvas

A home page that pans and zooms like a map. It starts empty: long-press an empty spot (or tap
**add** in the bar) to put something where you pressed, and drag things around.

- **clock**: the time, the date and the next alarm
- **battery & system**: the charge, the memory and the disk
- **now playing**: what plays, with previous, play/pause and next, and a slider to seek
- **note**: a markdown note, saved into a folder of the phone or into `/sdcard/Documents/Notes`
- **app**: any installed app's icon; a tap opens it, and it follows the app when it updates
- **folder**: up to twelve apps under one icon; an icon dragged onto a folder moves into it, and a
  long press inside takes it out again

The pencil in the bar turns on editing, where a cross removes what it is on. Pinch to zoom, drag to
pan, and the button with a frame fits everything on the screen.

It reads the phone's apps (names, packages, icons), the battery, memory and storage, what plays and
the alarm, and runs `omalauncher folders` to list the phone folders Linux can reach, plus
`omalauncher put` (or `mkdir` and `printf`) to save a note. Nothing leaves the phone.
