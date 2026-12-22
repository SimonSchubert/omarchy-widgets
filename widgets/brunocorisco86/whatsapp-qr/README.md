# WhatsApp QR

Tactical QR code widget for Omalauncher to quickly share your WhatsApp chat link or save your contact directly to someone's phone (vCard 3.0), styled with a sci-fi terminal aesthetic inspired by *Death Stranding*.

## Features

- **Dual QR modes** (1-tap toggle right on the tile or full screen):
  - **VCARD (Save Contact):** encodes a `VCARD 3.0` (`N`, `FN`, `TEL;TYPE=CELL:+...`, plus optional `ORG`, `EMAIL`, `URL`, and Instagram `X-SOCIALPROFILE`) so scanning offers to save your full contact straight to the address book. Empty fields are omitted to keep the QR code compact.
  - **WA (WhatsApp):** encodes `https://wa.me/<number>` with an optional pre-filled message to jump directly into chat.
- **Maximized QR tile:** no name header on the home tile so the QR code fills almost the entire widget area, framed with subtle corner reticle brackets in your active mode's color (`accent` for vCard, `green` for WA).
- **Full-screen view:** tap the tile to open an enlarged QR with your identity header, mode switcher, and quick actions (**Copy**, **Share**, **WhatsApp**, **Edit**).
- **Persistent local config:** name, company, phone number (digits extracted automatically), email, URL, Instagram handle/link, optional message, and last selected mode are saved with `persist`.
- **Sci-fi typography:** uses `Chakra Petch SemiBold` and `Share Tech Mono` (Google Fonts TTFs) with uppercase wide-tracked labels.
- **Bilingual UI:** English (`en`) and Portuguese (`pt`) via `strings { }`.
- **Theme-aware:** follows Omarchy theme colors (`accent`, `green`, `surface`, `border`, `foreground`, `muted`) while keeping a pure white high-contrast QR plate for reliable scanning.

## Requirements

- Arch Linux package: `qrencode` (declared in `requires { pacman: ["qrencode"] }`)
- Launcher supporting OWL `29` (`1.15.0+`)

## Setup

1. Tap the widget on your home screen.
2. Enter your **Name** (used in vCard), **WhatsApp number with country code** (e.g. `5511999999999` — for Brazil, include `55` + DDD + 9-digit mobile number so calls and SMS work when saved), plus optional **Company**, **Email**, **URL**, **Instagram** (`@handle` or profile link), and a **pre-filled message** for WhatsApp mode.
3. Tap **DEPLOY QR** / **GERAR QR**.

## Privacy & Security

- No personal data is hardcoded in the widget.
- QR codes are generated locally with `qrencode`; no phone number or contact info is sent to any external server.
- All shell arguments pass through `sh()` and URL message parameters pass through `enc()`.

## License

MIT
