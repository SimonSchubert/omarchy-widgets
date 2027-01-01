# Solar System

The planets around the Sun, the zodiac ring around them, and their positions for any date.

Open it from the app drawer. No network, no permissions, no shell commands and no packages: the positions are
worked out on the phone from the orbital elements.

## What it shows

- The Sun at the center, the orbits of Mercury through Pluto (not to scale) and, around them, the zodiac ring
  with its 12 signs and 5° ticks.
- **Astronomical**: where the planets really are around the Sun — heliocentric ecliptic longitudes, shown as
  filled dots on their orbits, Earth included.
- **Astrological**: where the planets appear from the Earth — geocentric ecliptic longitudes, shown as hollow
  rings on the same orbits in the accent color. Earth is the observer here and is not drawn.
- **Both**: the two layers side by side for comparison. The filled dots are the heliocentric positions and the
  hollow rings the geocentric ones. The rings have no labels in this mode; the orbit they sit on says which
  planet they are.
- **Tropical / Sidereal**: for the astrological layer, the tropical zodiac (equinox of date) or the sidereal
  zodiac with the Lahiri ayanamsa. The ayanamsa used is shown above the chart. The zodiac ring itself is
  always tropical.
- A **date**: live (updates every minute), or any date in the past. Type `YYYY-MM-DD` or `DD.MM.YYYY` and
  press Enter, or use the −/+ day, month and year buttons; **Today** goes back to live. A picked date is
  computed at 12:00 local time. Month and year stepping keep the day where they can: 31 March minus a month
  is 29 February.

## How it is computed

The mean orbital elements and their rates per century are the JPL "approximate positions of the planets" for
1800–2050. Each position solves Kepler's equation (four Newton steps), rotates from the orbital plane into
the ecliptic (inclination, perihelion and node), and precesses from J2000 to the equinox of date. The
astrological positions are the direction from the Earth to the planet in the same frame; the sidereal
positions subtract the Lahiri ayanamsa.

Against JPL Horizons on 2026-12-13 the geocentric longitudes agree to within 0.1° (Saturn, the worst,
about 0.07°; the inner planets and Pluto better than 0.01°).

## Limits

- Orbits are circles and the distances between them are squeezed non-linearly: it is a diagram, not a
  scale model.
- The elements fit 1800–2050. Outside that range the app says that the positions are approximate.
- Only the planets are shown; the Moon and the Sun as astrological points are not included.
- The astrological layer is longitude only: no houses, aspects or rising sign.

## Controls

- Chips at the top: **Astronomical**, **Astrological**, **Both**; and for the astrological layer **Tropical**
  or **Sidereal**.
- The date field at the bottom, the step buttons, and **Today**.
- The three colors in the legend: dots around the Sun, rings seen from Earth.

## License

MIT.
