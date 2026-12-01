# manga-a12

A port of [simonschubert/manga](../simonschubert/manga/) (MIT) for phones that can't run it:
the original draws its city and its close-up with AGSL shaders, which need Android 13, so on
Android 12 they show only the fallback fill. Here both are redrawn with Canvas, which works on
every launcher:

- the city is procedural Canvas: a sky for the hour, clouds after wttr.in's cloud cover, sun by
  day, moon and stars at night, two skylines with lit windows at night, a fire escape, rain when
  it's raining; reseeded every hour
- the close-up is a Canvas eye that blinks on a tap by day and sleeps at night, as the original

Everything else — the clock and weather captions, the notification caption, fastfetch and the
Hacker News panel — is unchanged from the original. MIT, like the original; credit to
Simon Schubert for the design.
