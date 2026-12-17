# sky.net

Live aircraft on a 3D globe. Zoom from the whole planet down to your street and tilt toward the horizon: planes fly at their altitude with trails, over real shores, roads, cities and airports. Tap a plane for its route, aircraft and flight data.

<img src="https://raw.githubusercontent.com/ErickWendel/sky-net/main/screenshot.jpg" width="300" alt="sky.net on a phone, with a selected flight's route, aircraft and altitude">

Source and updates: [github.com/ErickWendel/sky-net](https://github.com/ErickWendel/sky-net)

## Works offline

Planes already downloaded keep flying to their destinations (their known route, or the likeliest airport ahead) and land there, so without a connection the globe still opens with every saved plane where it should be by now. The maps are cut into tiles once, after you tap "get" (about 70 MB of Natural Earth data), and kept on the phone.

## Light on battery

It draws only while its page is on screen; its downloads run apart from the face and stop on their own. Downloads are small and spaced out: every plane in the world once every 15 minutes, a close-up area once a minute.

## Using it

- From far off, each region shows as a bubble with its number of planes; tap one to fly there.
- Tap the 🔒 button at the bottom to drag, flick, pinch to zoom, twist to turn and move two fingers up or down to tilt. Tap it again to give swipes back to the home screen.
- 🔍 finds a flight by its number (AC123 or ACA123), call sign or registration, in the planes already on the phone first and online only when it isn't there. Suggestions show as you type, and with nothing typed your recent searches are listed; tap one, and the globe flies to that plane and follows it. A followed plane is still followed after the launcher restarts.
- A selected or followed plane shows its way on the map: a yellow line ahead to where it lands and a dashed one behind from where it took off, both through the plane at its height. While following, "heading up" turns the view so the plane flies up the screen, two fingers zoom and turn at once, and moving the map keeps following ("⌖ plane" brings the view back). "focus" on the card draws only that plane and its way, so you can zoom out to its destination; ✕ or "details" on the side put the card away while it keeps following.
- The card shows the airports' cities and names (offline too, once looked up), a bar that fills from departure to destination, and when the plane should land. On a flight yourself? Tap "✈ I'm on this flight": "location" then goes to that plane, where the phone has no location fix in the air.
- Waiting for a flight at the gate (a search for one that is not flying yet waits at its departure airport)? Tap "🛫 taking off now" when it leaves: from then on it is flown along its route by the clock (a 20-minute climb, then the cruise speed learned for that flight or route from earlier downloads, 480 kt when none), so it moves and shows its arrival time even with no internet in the air. The real plane replaces the estimate as soon as it is seen.
- The card shows departure and arrival in each airport's own time (and yours, with the difference), from a time zone table fetched once and kept offline.
- The screen in the plane says when you land? Tap ✎ next to "lands" on the card and type the arrival time in the destination's time (09:05) or the time left (2h15): with no live position, the plane is placed and its arrival shown by what you typed.
- The buttons on the side zoom, tilt, jump to your location (with its saved planes, offline too) and show the whole globe; ⚙ picks the city and the data source.

## Data and credits

- Aircraft: [OpenSky Network](https://opensky-network.org) and [adsb.lol](https://adsb.lol)
- Routes and aircraft: [adsbdb.com](https://www.adsbdb.com)
- Routes: [adsb.lol](https://adsb.lol) route data · Aircraft: [adsb.fi](https://adsb.fi)
- Airport time zones: [OpenFlights](https://openflights.org/data) (ODbL)
- Maps: [Natural Earth](https://www.naturalearthdata.com)
- World coastlines and globe style: [weather net](../../../widgets/boogercheeseonrye/weather-net) by boogercheeseonrye (MIT)

## License

MIT
