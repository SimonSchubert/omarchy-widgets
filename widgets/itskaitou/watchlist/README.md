# watchlist

A stock and crypto watchlist over a city at night. The tile shows the day's top gainers. Tap it for a full chart:
candles and volume, a live price tag, 1H to ALL, pinch to zoom, symbol search, and a list you can reorder
(tap EDIT, then drag the grips).

On the chart, drag or hold to read a candle's open, high, low and close. Tap to pin the crosshair.

Quotes and search come from TradingView, history from Coinbase and Yahoo Finance. Some quotes are delayed.

## Swap the picture or the font

Open `widget.owl` and look for **MAKE IT YOURS** near the top. Change what is right of the `=` on any of these lines:

```owl
let tilePicture = nightBg         // behind the tile
let screenPicture = nightBgFull   // faint, behind the full screen
let labelFont = pixelFont         // tickers and labels
let numberFont = jostFont         // prices and other text
```

Each one takes a link in quotes:

```owl
let tilePicture = "https://example.com/my-city.jpg"
let labelFont = "https://raw.githubusercontent.com/google/fonts/main/ofl/silkscreen/Silkscreen-Regular.ttf"
```

## License

The code is MIT. The city picture, the brand names in it and the pixel lettering are not the author's and are not
covered by that license, so swap them if you reuse this widget. The number font is
[Jost](https://github.com/indestructible-type/Jost), under the SIL Open Font License 1.1.
