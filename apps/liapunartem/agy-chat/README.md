# Agy Chat

Self-contained OWL app (OWL 29) for **Antigravity CLI (`agy`)** over **Agent Client Protocol (`agy acp --stdio`)** for **Omalauncher**.

## Features

- **Interactive in-chat tool approvals** (`session/request_permission`) — approval card above the composer with command/path preview and Allow / Deny actions (plus push notifications and `⚠` sidebar badge for background sessions).
- **Live persistent ACP sessions** — streaming text, thinking (`agent_thought_chunk`), tool calls (`tool_call` / `tool_call_update`), soft cancel (`session/cancel`), session fork (`session/fork`), and idle worker eviction with transparent `session/resume`.
- **On-the-fly model, thinking level, and mode controls:**
  - 5 modes: `Auto` (`auto`, default), `Edits` (`accept-edits`), `Ask all` (`default`), `Plan` (`plan`), and optional `Full` (`full`, manual opt-in using `--dangerously-skip-permissions`).
  - Thinking level (`thought_level`): `Low` / `Med` / `High` / `Extra`.
  - Dynamic model list discovered directly from ACP / `agy models` (no hardcoded model IDs).
- **Projects, parallel sessions, working directory (`cwd`)**, Linux file browser, native ACP `image` attachments, and live `agy usage --json` quotas.
- **Automatic localization:** English by default with Ukrainian (`uk`) alternative following the launcher/phone language (`strings { en { ... } uk { ... } }` and `lang()`).

## Prerequisites

- **Linux (Arch)** enabled in Omalauncher with `python` (declared via `requires`).
- **Antigravity CLI (`agy`)** installed in `PATH` and signed in.
- **Git** (`git`) is optional — detected automatically at runtime for `git init` when creating projects.

## Structure

```text
agy-chat/
├── build.py                # Builds self-contained dist/app.owl + checks + --install/--check/--store
├── src/
│   ├── acp_client.py       # JSON-RPC 2.0 client for `agy acp --stdio` + AcpWorkerPool + i18n
│   ├── daemon.py           # Persistent background daemon: sessions, projects, approvals, quotas
│   ├── bridge.py           # Stateless OWL stream viewer (`stream(...) json`) + cold snapshot
│   ├── ctl.py              # Thin command controller (writes to daemon-inbox)
│   └── app.owl             # OWL 29 UI (English + Ukrainian via `strings`)
├── tests/
│   └── test_acp.py         # Unit tests (mock ACP server, approvals, i18n, git check, cwd invariants)
└── dist/
    └── app.owl             # Built self-contained OWL app
```

## Build & Verification

```bash
python3 -m unittest discover -s tests -v
python3 build.py --check
```

Export to an `omarchy-widgets` fork:

```bash
python3 build.py --store /path/to/omarchy-widgets --author <github-username>
```

## Isolated State

- Installed app: `~/.config/omalauncher/widgets/agy-chat.owl`
- Cache & state: `~/.cache/agy-chat/`
- Phone uploads: `~/Downloads/agy-chat-uploads/`
