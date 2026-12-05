# atelier

Seven home pages in one look: paper, clay and ink. Real paper texture under a light that slowly wanders,
embossed cards, a warm clay accent, Newsreader for the words. The pages share one clock, and the cut-paper
hills run on from one page to the next.

1. **Today** (this face's first page): the weather, what's next on your calendar, messages, mail, the rest
   of your notifications, the next alarm, what's playing, and Brief me.
2. **AI**: the time and a ball of clay. Tap it and talk; the answer comes on a card and is read aloud.
   The speaker by the battery chooses the voice, or silence.
3. **Day**: today's events as cards, with a few gentle moments suggested between them.
4. **Reply**: the newest message you can answer from its notification, with a reply drafted for you in the
   tone you pick. Nothing is sent until you tap Send.
5. **Journey**: your next trip from the calendar, over a sea of seigaiha waves.
6. **Focus**: what's playing, a clay dial for the volume, and 50 minutes of deep work with Do Not Disturb.
7. **Switches**: torch, Do Not Disturb and ringer, and a good-night suggestion.

The slot at the foot of every page opens your apps.

## The AI

Everything except the AI works with no packages installed. The AI is one shell script,
`~/.local/share/atelier/ai`. A store face can only be its pages, so Today and Switches carry the script
as plain text (`let aiCode`) and write it to that file unless the file is that text already; every page
then runs `bash ~/.local/share/atelier/ai ...`. Read it there before you install.

- It answers with **Claude Code** (`claude -p`, with no tools but web search for a spoken question, and none
  at all for drafts and the day's suggestions), which has to be installed in Linux and signed in. Without it
  the pages say so and everything else carries on.
- What it sends to Claude, through your own Claude Code: what you said; for a brief, the titles of the
  notifications waiting (up to eight); for a draft, the message being answered; your calendar's next three
  days, the weather and the phone's rough location. Nothing else leaves the phone, and nothing is stored
  outside `~/.local/share/atelier`.
- It needs jq, curl and python, and speaks with RHVoice through PulseAudio. Those packages are in
  `requires` on the AI page, whose tile offers to install them; until then the other pages draw as usual,
  but nothing is drafted or suggested.
- The weather is wttr.in's, by your network's location. Today shows °F where the phone's region uses it
  and °C elsewhere; the AI goes by where the phone is, and `bash ~/.local/share/atelier/ai units metric`
  (or `us`, or `auto`) settles it.

MIT. Icons are Lucide (ISC); the paper is a scan from ambientCG (CC0); the fonts are Newsreader and Hanken Grotesk (OFL),
loaded from Google Fonts' repository.
