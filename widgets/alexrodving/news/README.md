# news

A home-screen widget with the latest headlines from Russian RSS feeds.

## What it shows

The tile lists the newest titles of the chosen feed with how long ago each was published.
Tapping the tile opens the full-screen list: every item with its lead, author and time, and a
row of buttons to switch between the feeds. Pulling the list down refreshes it.

## Feeds

- Habr
- Lenta.ru
- TASS
- RIA Novosti
- Kommersant

## What it needs

`python` (Arch), which the widget uses to fetch and parse the feeds. The command is in the file;
nothing is downloaded or installed at run time.

## License

MIT.
