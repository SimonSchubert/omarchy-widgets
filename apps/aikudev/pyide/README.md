# PyIDE

A full Python IDE app for Omalauncher (`v1.6.0`), built with embedded `micro` syntax editing, a smooth native `Raw` editor mode, real Python execution, interactive Terminal / REPL / `pdb`, offline-capable `venv + pip` management, an optional AI coding assistant, and customizable floating dev pets.

## Features

- **Dual Editor (`Code | Raw`)**
  - **Code:** Embedded `micro` editor with truecolor syntax highlighting synced to the active theme, autosave, and auto-reload.
  - **Raw:** Smooth native `Input` editor with a pinned left line-number gutter and horizontal scrolling (zero line-number drift on long lines).
- **Output & Traceback Console:** Run scripts via system Python or managed `venv`, view exit code & timing, filter `STDOUT`/`STDERR`, pass inline `Args`/`Stdin`, detect `input()` calls with one-tap `Run in Term`, and inspect traceback lines directly.
- **Embedded Terminal:** Shell, Python REPL, `Run File` (with fresh restart button), `Debug (pdb)`, optional in-app AI agent (`agy`), and pop-out terminal.
- **First-Time Setup Wizard:** Checks Python, `micro`, `venv + pip`, workspace (`~/PyIDE/`), and `pacman` lock status, with theme & font-size selection and offline `ensurepip` bootstrap.
- **Pip & Packages:** Managed `venv + pip` install/uninstall, `requirements.txt` export, popular package quick-list (`pip` and `pacman`), and stale `/var/lib/pacman/db.lck` detection with a guarded `Repair Lock` button.
- **Files, Samples & Tools:** Workspace browser with recent strip, CRUD actions, 10 built-in sample scripts, Find/Replace/Goto, AST Outline & Diagnostics, 12-snippet Python reference, and pinch/slider font zoom (`8–22sp`).
- **AI Integration & Pets Studio (Optional):** Edit/new-file/diff workflow using an installed CLI agent (`agy`) with automatic backup, unified diff, and one-tap Undo/Keep, plus 6 built-in SVG mascots, a floating draggable chat bubble (`PyDev Pet`), and AI SVG mascot generation/editing.
- **7 Themes & Settings:** One Dark, Dracula, Monokai, Solarized, OLED, Light, and System, plus tab size, indentation, line numbers, word wrap, timeout, and default run flags.

## Requirements

- `python` (Arch `core`)
- `micro` (Arch `extra`)
- Optional: `agy` CLI for in-app AI editing and Pets Studio AI generation

## Permissions / Shell Notes

- **Package installs (`pacman -S --noconfirm <pkg>`):** Triggered only when a user taps a `pacman` button in Pip & Packages.
- **Stale lock repair (`rm -f /var/lib/pacman/db.lck`):** Triggered only when a user explicitly taps `Repair Lock` inside the terminal, guarded by `if ! pgrep -x pacman >/dev/null`.
- **Offline `venv` bootstrap:** Uses Python's bundled `ensurepip` wheel to initialize `~/.local/state/pyide/venv` without system `python-pip`.
- **Readable backend & sandboxing:** The Python helper (`ide.py`) is embedded as readable plain text (no base64) and written to `~/.local/state/pyide/ide.py` on launch; file browsing and edits are sandboxed to `~/PyIDE/` (plus pet SVGs in `~/.local/state/pyide/pets/` for editing), and deleting symlinks unlinks only the link.
- **AI CLI modes:** Read-only `Explain` (and SVG design/edit) runs `agy` with `--mode plan`; edit actions use `--mode accept-edits` with backup, unified diff, and undo. No internal Antigravity HTTP APIs are called.
- **Local state:** Stored under `~/.local/state/pyide/`; user Python projects live under `~/PyIDE/`.

## License

MIT — built by [AikuDev](https://github.com/aikudev)
