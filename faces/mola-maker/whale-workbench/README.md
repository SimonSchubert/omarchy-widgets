# Whale Workbench

A pixel-art home-page face for Omalauncher. It shows live AI agent sessions, a work log, local Android and Linux tools, and subagent controls.

This store folder contains only `face.owl` and this README. The face does not download, install, or update companion files.

## What the face needs

The face talks to a local companion bridge and optional user-supplied artwork. Those files are **not** shipped in this folder.

| Piece | Role |
| --- | --- |
| Companion bridge and OAR helper | Session snapshots, prompts, settings, and backend detection |
| Sprite frames, background, and pixel font | Optional artwork. The page falls back to a built-in pixel background when they are missing |
| Local agent host | The process the bridge connects to for live sessions |

External sprite and font assets are **user-supplied and not covered by the MIT license** of this face. Obtain them yourself and follow the original authors' terms. The companion installer may fetch third-party artwork and a pixel font; those files stay outside this store submission.

## Packages

Install the Arch packages declared in `face.owl`:

```bash
pacman -S --needed python openssl nodejs
```

The companion OAR helper also needs `npm` and Node.js 24 or newer. Phone control, if you use it, needs the companion's optional Android controller APK.

## Manual companion setup

Install the companion yourself from the public repository:

https://github.com/Mola-maker/dsh-whale-widget

Follow that repository's README. A typical local install looks like:

```bash
pacman -S --needed python python-pillow openssl nodejs npm
git clone https://github.com/Mola-maker/dsh-whale-widget.git
cd dsh-whale-widget
python3 install.py
```

The installer writes the bridge, helper scripts, and any user-supplied assets under `~/.config/omalauncher/widgets`. It does not change this store face.

After the files are in place:

1. Start the local agent host with the companion's documented command, or use **启动本机代理** on the face once the bridge is present.
2. Copy the full launch URL, including its token, into `~/.config/dsh-whale/config.json`:

   ```json
   {"launchUrl":"http://127.0.0.1:3080/?token=..."}
   ```

3. Restrict that file to the current user (`chmod 600`). Remote hosts must use HTTPS. Plain HTTP is only for loopback addresses.

Keep the host terminal open while you use live sessions.

## When companion files are missing

If `~/.config/omalauncher/widgets/dsh-whale-bridge.py` is absent, the face stays usable as a page and shows a setup notice. Session commands return a clear "see the face README" result instead of failing the layout. There is no download or install button on the face.

If sprite frames or the pixel font are missing, the face keeps the built-in deep-sea pixel background and continues to show text and controls.

## License

The OWL face and this README are MIT licensed. Companion code from the linked repository is MIT licensed there. External sprite sheets, character art, and the optional pixel font are user-supplied and are **not** under MIT.
