# atelier

Your whole home on one sheet of paper: real paper texture under a light that slowly wanders, embossed cards,
a warm clay accent, Newsreader for the words, and cut-paper hills along the bottom.

Along the foot of the page lies a paper card with a groove pressed into it, and in the groove a clay knob and
a mark for each page. Tap a mark, or slide the knob along the groove, and the sheet turns into that page where
it lies: the new paper soaks out from the knob like ink, the hills rise or sink and take the page's colours, the
cards sink into the paper and the new page's lift out of it. Hold the card to choose which pages it has and in
what order. By each mark is a sign of what that page has for you, and back after a while away the sheet can
turn by itself to the page that fits the moment. By night the paper is dark, following the phone's dark theme
(or always light or dark, from Switches).

- **AI**: the time and a ball of clay. Tap it and talk; the answer comes on a card and is read aloud.
  The speaker by the battery chooses the voice, or silence. From any other page, the orb sits in the corner:
  tap it there to talk.
- **Today**: the weather, what's next on your calendar, messages, mail, the rest of your notifications, the
  next alarm, what's playing, and Brief me.
- **Day**: today's events as cards, with a few gentle moments suggested between them.
- **Replies**: the messages waiting on you, with a reply drafted in the tone you pick; nothing is sent until
  you tap Send. Under **Recent**, each message stays after its notification goes (two weeks at most, on the
  phone only), so you can still answer later: the reply is copied and the app opens on that conversation.
- **Journey**: your next trip from the calendar, over a sea of seigaiha waves.
- **Focus**: what's playing, a clay dial for the volume, and 50 minutes of deep work with Do Not Disturb.
- **Switches**: torch, Do Not Disturb, ringer, night paper, and a good-night suggestion.
- **Workbench**: Claude Code's sessions running now and the latest ones to pick up again, Codex's, and Arch:
  its packages, kernel and last upgrade. It reads them from `~/.claude` and `~/.codex` on the phone, only
  while the sheet is the Workbench, and opens on what it showed last while it looks again.

Along the top, the battery shows its percentage inside it, with a clay bolt beside it while it charges.

4.0 is the seven pages of 3.0 as one face: they no longer sit side by side on home, but turn into each other.

## The AI

The AI is one shell script, `~/.local/share/atelier/ai`. A store face can only be its page, so the face carries
the script as plain text (`let aiCode`) and writes it to that file unless the file is that text already; the
face then runs `bash ~/.local/share/atelier/ai ...`. Read it there before you install.

- It answers with **Claude Code** (`claude -p`), which has to be installed in Linux and signed in. A plain
  question may use web search; a brief, or a question with notifications in it, runs with no tools at all
  (notification text is written by others), and so do drafts and the day's suggestions. Without Claude Code
  the face says so and everything else carries on.
- What it sends to Claude, through your own Claude Code: what you said; for a brief, the titles of the
  notifications waiting (up to eight); for a draft, the message being answered (from Recent, the last few of that conversation); your calendar's next three
  days, the weather and the phone's rough location. Nothing else leaves the phone, and nothing is stored
  outside `~/.local/share/atelier`.
- It needs jq, curl and python, and speaks with RHVoice through PulseAudio. Those packages are in `requires`,
  so the face offers to install them first.
- The weather is wttr.in's, by your network's location. Temperatures are °F where the phone's region uses
  them and °C elsewhere; `bash ~/.local/share/atelier/ai units metric` (or `us`, or `auto`) settles it.

MIT. Icons are Lucide (ISC); the paper is a scan from ambientCG (CC0); the fonts are Newsreader and Hanken Grotesk (OFL),
loaded from Google Fonts' repository.
