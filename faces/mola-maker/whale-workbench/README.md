# Whale Workbench

A self-contained pixel workbench for the coding agents already installed on the phone.

The face keeps the original deep-sea shell: gradient background, header, rounded action buttons, view tabs, whale-girl stage, crew cards, and settings tabs. `android.agents` supplies the crew. A short `ps` listing marks which crew members are running. The whale-girl frames are the original pixel sheets, nearest-neighbor scaled and embedded in `face.owl`. The face does not control the phone or store keys.

Labels use the original Zpix pixel font, loaded by URL from the v3.1.11 release:

`https://github.com/SolidZORO/zpix-pixel-font/releases/download/v3.1.11/zpix.ttf`

The font file is not stored in this folder. Kickers and status marks stay in mono, as in the original face. The tab row keeps the original button size and scrolls, so Settings stays reachable on a narrow phone.

## Use

1. Install the face from the store.
2. Use the tabs: **Chat**, **Work**, **Apps**, **Desktop**, **Crew**, and **Settings**.
3. On Chat, tap a crew member, type a question, and tap **Send**. The reply opens in that agent.
4. Tap **open** on a crew row to open that agent.
5. Tap the whale-girl to poke, or long-press to tickle.
6. Settings has three tabs:
   - **Runtime** lists installed agents and can open or ask one.
   - **API** keeps local model notes: route, name, URL, protocol, model, context, and max output. Keys stay with the agent.
   - **Advanced** opens agent settings, appearance, and the home folder.

Crew limits on the Crew tab are saved on this face only.

## Packages

```bash
pacman -S --needed procps-ng
```

`ps` comes from `procps-ng` and is used only to see whether an installed agent process is running.

## Language

UI text lives in `strings`. English is the default. Chinese is included as `zh`.

## License

The face code and this README are MIT. The embedded whale-girl pixel frames are the original character art and are not relicensed by this face. Zpix is loaded from its upstream release and is not relicensed by this face.
