# AI WorkStation Mobile

Mobile client for the [OpenCode](https://opencode.ai) AI agent for Omalauncher.

AI WorkStation Mobile runs a small local server on `127.0.0.1:8741` and opens a Chromium window with
chats, topics, tool activity, usage limits and home-screen widgets. The OWL app is a self-contained
launcher/installer: its Install/Update action writes the readable server and web page files embedded
in `app.owl` to `/root/.local/share/ai-workstation-mobile`, and the Open action starts the app. It
also links to https://github.com/ADaMNoue/ai-workstation-mobile and DonationAlerts.

The embedded install command only writes the readable files included in `app.owl` locally; it does not
download or run anything from the network. Marking the local `run.sh`/`server.py` executable and
restarting the local server if it is already running are the only permission/process steps.

## Features

- Chats and topics with streaming answers, forms, permissions and stop button.
- Activity panel ("Ход работы") with reasoning, tool calls and events.
- Top limit bar: active model selector, DeepSeek balance and daily/weekly spend converted to the currency of the selected language (Russian ₽ RUB, English $ USD, German/French € EUR, Japanese ¥ JPY, Chinese ¥ CNY).
- Photo gallery attachments (`omalauncher pick`) and file attachments, emoji picker.
- Dashboard: themes and icon-field style, calculator, GitHub PR notifications, clock, weather, calendar tasks and Binance crypto chart.
- Themes (including 10 graffiti styles), fonts, panel appearance, icon-field style (Normal / Transparent) and OpenCode connection diagnostics (OpenCode is the only supported backend).
- Six interface languages: English, Russian, German, Japanese, Chinese and French, including chat welcome, permission cards, questions and errors. The active language flag is a compact button in the top row of the chat screen; it opens a compact two-column language picker. The choice is stored in the browser and can also be set with `?lang=en|ru|de|ja|zh|fr`. Languages are not in the bottom icon bar; themes live on their own 🎨 tab.
- Calculator tab (buttons and keyboard) and PR notifications tab (GitHub notifications for pull requests, unread badge, refresh and open in phone browser). The GitHub token is read from `~/.git-credentials` only when the PR notifications tab is opened, never at launch.
- Bottom widget tabs are separate rounded tabs spaced evenly: 3 mm from the screen edges and 3 mm between tabs; they can be reordered by dragging and the saved order is kept in the browser.
- Per-start random access token: every request without it is rejected, including `/config/` and `/pick-photo`.
- Model switching leaves `opencode.json` unchanged and reports an error when the file cannot be parsed as JSON.
- Built-in donation link and SVG QR code in settings and sidebar.
- Automatic local OpenCode service startup, connection recovery, single-instance launch (the local server stops when the window closes) and one crash restart.

## Requirements

- Omalauncher Linux (Arch Linux ARM under proot).
- `python`, `curl`, `chromium` (declared in `requires`).
- Only the local OpenCode service is supported; OpenAI-compatible/custom API modes were removed.
- OpenCode installed and its background service running for full chat functionality.

## Important: Russian keyboard input and Chromium for Testing 161

In Chromium 159 and older under Wayland, Cyrillic typed on the system keyboard never reaches web
pages: omalauncher injects characters outside the base US layout through spare xkb keymap slots
above `evdev KEY_MAX`, which Chromium drops, and Chromium does not re-read keymap updates
(see omalauncher issue #411: https://github.com/SimonSchubert/omalauncher/issues/411).

To get working Russian input, use **Chrome for Testing 161**:

- install it to `/opt/chromium-161` (for example
  `npx @puppeteer/browsers install chrome@161.0.8219.4 --path /opt/chromium-161` or download from
  https://googlechromelabs.github.io/chrome-for-testing/);
- make `/usr/local/bin/chromium` point to `/opt/chromium-161/chrome`;
- the app's `run.sh` already passes `chrome-for-testing-config.json` and flags that hide the Chrome
  for Testing infobar.

With Chromium for Testing 161 Russian input from the system keyboard works normally.

## Interface languages

The app UI is translated into English, Russian, German, Japanese, Chinese and French. The active
language flag is a compact button in the top row of the chat screen; it opens the compact two-column language picker. Themes and the icon-field style are on the 🎨 tab in the bottom icon bar.
The preview screenshot is taken from the English UI welcome screen with a hidden balance; no API keys or personal data are shown.

## Files embedded in app.owl

- `server.py` — local HTTP server and OpenCode API proxy.
- `run.sh` — starts the server and Chromium window.
- `index.html`, `style.css`, `app.js` — the client web page and UI.
- `icon.svg`, `icon-user.svg`, `silk.svg`, `donationalerts-qr.svg`, `chrome-for-testing-config.json` — assets and config.
