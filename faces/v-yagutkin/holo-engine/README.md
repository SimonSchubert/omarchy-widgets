# Holo Engine

A full-screen holographic clock with eight scenes, ten color palettes and motion controls. Tap the arrows to switch scenes. Open the gear menu and select Style to change the Phantom companion or calibrate tilt. The preview shows Elyra in the red palette.

The face reads the clock, battery, alarm, device modes and motion. Installed app information is used to open the clock and calendar. The optional gallery button creates a local folder and opens the Omalauncher file picker. The launcher supplies `omalauncher`. The package list includes Bash and Coreutils.

## Holo Engine artwork

The MIT license covers the source code and all original graphics included in this release. The full license follows below. A background chosen by the user stays outside the distribution.

## Embedded assets

Elyra also has an independent wing texture (av_elyra_wing), made with the same source process and MIT license as her portrait. Each Phantom character has a transparent portrait, a depth map for parallax and a settings thumbnail. The file embeds all three as WebP. The engine applies the selected palette at runtime.

| Name | Mode | Description | Source | License |
|---|---|---|---|---|
| Void Cat (`void_cat`) | Phantom | A seated night cat with a luminous pendant and animated eyes. | Original project artwork created specifically for Holo Engine with AI assistance. Local WebP preparation and depth processing. | MIT |
| Cosmonaut (`cosmonaut`) | Phantom | An orbital explorer in a pressure suit with a moving reflection on the visor. | Original project artwork created specifically for Holo Engine with AI assistance. Local WebP preparation and depth processing. | MIT |
| Inferno (`inferno`) | Phantom | A horned apparition with a glowing chest sigil and drifting mist. | Original project artwork created specifically for Holo Engine with AI assistance. Local WebP preparation and depth processing. | MIT |
| Elyra (`elyra`) | Phantom | A silver-haired companion with a faceted crystal wing. She reacts to taps with a glance, smile, wink, head tilt or hand gesture. A fast series of alternating tilts can surprise her. | Original project artwork created specifically for Holo Engine with ChatGPT image generation. Local WebP preparation and depth processing. | MIT |
| Night Unicorn (`night_unicorn`) | Phantom | A small unicorn with a glowing horn, a flowing tail and a floating projection disc. | Original project artwork created specifically for Holo Engine with AI assistance. Local WebP preparation and depth processing. | MIT |
| Lensed black hole (`img_black_hole`) | Singularity | Accretion disc and light bending around the event horizon. | Original AI-assisted artwork created for Holo Engine and processed locally. | MIT |
| Plasma flow (`img_plasma_flow`) | Singularity | A repeating turbulence texture used to animate the disc. | Generated procedurally for Holo Engine with ImageMagick. | MIT |
| Earth map (`img_earth_map`) | Terra | A monochrome equirectangular map projected onto the globe. | Original AI-assisted illustration created for Holo Engine and processed locally. | MIT |

## Procedural graphics

| Name | Mode | Description | Source | License |
|---|---|---|---|---|
| Projection system | All modes | Beam, emitter, scan lines, rings and overlays. | Original Holo Engine AGSL and OWL Canvas code. | MIT |
| Holographic clock | Clock | Segmented time display and depth effects. | Original Holo Engine drawing code. | MIT |
| Particle digits | Swarm | Particles that rearrange to form digits. | Original Holo Engine particle code. | MIT |
| Reactor core | Reactor | Pulsing core and concentric coils. | Original Holo Engine shader and vector drawing code. | MIT |
| Orbital model | Orbital | Moving orbits and celestial objects. | Original Holo Engine shader and vector drawing code. | MIT |
| Hyper Cube | Cube | Rotating wireframe and internal geometry. | Original Holo Engine projection code. | MIT |
| Release preview | Phantom | Screenshot of Elyra rendered in Holo Engine. | Captured locally with owl-check. | MIT |

## License

MIT License

Copyright (c) 2026 v-yagutkin and Holo Engine contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
