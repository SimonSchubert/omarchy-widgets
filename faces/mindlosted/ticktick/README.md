# TickTick Face

A full-screen TickTick start page left of your main home screen (`page: 0`):
grouped by date (`Overdue`, `Today`, `Tomorrow`, then by day), with a monthly
Calendar view, list & date filters, live search, rich quick-add, swipe-to-complete
with a 4-second undo window, interactive checklists, inline task editing, and
two-column layout when rotated or unfolded.

## Setup

1. In TickTick, generate a Personal API Token (Settings → Account → API
   Token / Developer).
2. Paste it into the face's setup screen. The token is stored as an OWL
   `secret`: encrypted by the launcher, kept on this phone only, and sent
   only to `api.ticktick.com` in the `Authorization` header. Sign Out
   forgets it.

No Linux packages are needed — all API calls go through the launcher's own
`http()` / `post()`, so the face works before Linux is installed.

## Features

- **Full-Screen Face:** Fills the screen with frosted glass cards and clears
  the navigation bar and keyboard (`screenInset`).
- **Date & Calendar Views:** Switch between `All`, `Today`, `Upcoming`, and
  `Calendar` (monthly grid with priority dots and a per-day agenda).
- **List Filter & Live Search:** Filter by Inbox or any TickTick project list,
  or toggle `⌕` to search across titles, notes, and list names.
- **Rich Quick-Add (`＋`):** Set due date (`None`, `Today`, `Tomorrow`, or the
  selected calendar day), priority, and target project list.
- **Task Detail Sheet:** Tap any task to edit its title/notes, toggle checklist
  subtasks, reschedule (`Today`, `Tomorrow`, `+1 Week`, `No Date`), change
  priority, complete, delete, or open in the TickTick Android app (`↗`).
- **Swipe & Undo:** Tap `☐` or swipe a task right to complete it with a
  4-second **Undo** banner before sending `/complete` to TickTick.

## Notes

- Demo mode (button on the setup screen) shows sample tasks and checklists
  without an account; that is what the store preview shows.
- Community integration, not affiliated with TickTick.
