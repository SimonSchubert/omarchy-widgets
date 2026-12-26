# Datalyst

A Datalyst tile and full-screen panel for Omalauncher. Create trackers and log check-ins on the phone, or connect Datalyst Cloud with an API key to sync with the Datalyst app. You can also send a plain-language note to an agent that has Datalyst MCP configured.

## Modes

### Local mode (default)

Local mode needs no account, server or connection. Trackers and today's check-ins live in this widget's persisted values on the phone.

- Tap the tile to open the panel.
- Add a tracker as Yes / no, Number or 0 to 10.
- Tap a Yes / no tracker on the tile to toggle today's answer.
- Enter a number for Number or 0 to 10 trackers in the panel.
- Remove a local tracker with its x button and confirm.
- Check-ins are keyed by the phone's local date, so the tile starts fresh each day.

Local trackers stay on this phone. Agent logging does not write to local-only trackers.

### Datalyst Cloud

Cloud mode uses the Datalyst remote MCP server at `https://www.datalyst.one/api/mcp`.

1. In Datalyst, open Settings, API keys and agents.
2. Create an API key with read and write access.
3. In the widget panel, choose Datalyst Cloud, paste the key and submit.

The key is stored as an OWL secret. The launcher encrypts it on the phone, keeps it out of the persisted widget values, and sends it only to the fixed Datalyst Cloud host. Cloud mode reads today's check-ins, logs Yes / no, Number and 0 to 10 values, and creates a daily tracker with one variable. CATEGORY values are left for the Datalyst app.

The key can be removed with sign out. Revoke it in Datalyst if it was ever exposed.

### Ask an agent

Ask an agent opens the default coding agent installed in Linux with the note as a prompt. The agent needs Datalyst MCP configured already, either for Datalyst Cloud or for your own Datalyst server. The agent only logs what the note says and leaves local-only trackers alone.

Self-hosted Datalyst is not a direct Cloud mode target in this widget. OWL secrets can only go to a fixed `https://` host written in the file, so direct API key calls to an arbitrary self-hosted address are rejected by the launcher compiler. Use your agent's Datalyst MCP setup for a self-hosted server.

## Privacy

- Local mode makes no network requests.
- Cloud mode sends requests only after you add a key or tap an action in Cloud mode.
- Ask an agent hands the note to the selected agent. That agent's own Datalyst MCP connection decides where the note goes and what is logged.
- Do not put passwords, keys, financial numbers or other secrets in a note.

## Source

- [Datalyst](https://www.datalyst.one)
- [Datalyst MCP endpoint](https://www.datalyst.one/api/mcp)
