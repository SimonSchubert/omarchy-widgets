# School timetable

A home-screen timetable for school or college: one week of lessons with the start and end
time, class, group, subject and room. The tile shows the day's lessons, highlights the
lesson going on now and says what comes next, and a tap on ✎ opens the editor.

## What it shows

- Today's lessons in time order, with the lesson going on now in red and a progress bar.
- The next lesson, a break or a free window with the minutes until it starts; after the last
  bell it says the lessons are over, and in the evening or on a day off it shows the next
  school day.
- ‹ and › step through the week; the middle button brings you back to today.
- Days without lessons are skipped when it looks ahead, so Sunday shows Monday.

It ships with a sample week marked **Sample week · tap ✎ to set up**. The sample is never
highlighted as a live lesson; saving your own week replaces it completely.

## Filling it in

Tap ✎, pick a day, add the lessons and press **Save**. Times are HH:mm (24-hour). Rows left
completely empty are dropped on save; a row with any field filled in is kept.

### With an agent

The editor has a **fill with an agent** button that opens a terminal with the default agent
and tells it everything it needs. An agent or a script can also fill the widget directly:

```sh
owl-send market-<author>-school.owl set custom '<json>'
```

`custom` is a map whose keys are `0` for Monday through `6` for Sunday, and whose values are
lists of lessons. Each lesson is:

```json
{"s": "08:00", "e": "08:45", "cls": "9A", "subj": "Math", "grp": "", "room": "101"}
```

- `s` and `e` are the start and end in HH:mm; both are needed for the live status.
- `cls`, `subj`, `grp` and `room` are text; `grp` and `room` may be empty.
- Lessons may be written in any order: the tile sorts them by start time.

Example:

```sh
owl-send market-you-school.owl set custom '{"0": [{"s": "08:00", "e": "08:45", "cls": "9A", "subj": "Math", "grp": "", "room": "101"}], "1": [{"s": "09:00", "e": "09:45", "cls": "10B", "subj": "Physics", "grp": "1", "room": "204"}]}'
```

Setting `custom` replaces the sample week at once. The state is persisted, so it survives
restarts and updates of the widget.

## Privacy

No network, no commands, no packages and no Android permissions. The timetable stays in the
launcher's own persisted state on the phone.

## Languages

The interface is translated into English and Russian; other languages fall back to English.
