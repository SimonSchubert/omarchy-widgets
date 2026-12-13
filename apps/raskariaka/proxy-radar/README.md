# proxy radar

Working proxies for Telegram and for the browser, found and probed on the phone itself.

The finder is the Python carried inside `app.owl`: on open the app writes it into its own cache
folder (`~/.cache/proxy-radar/tgproxy.py`) and runs it from there. That is why the code travels in
the app — a store folder holds only `app.owl`, `preview.png`, this file and `previews/`, so there is
no second file to ship, and nothing to install but the packages below.

It walks about twenty public sites that publish proxy lists and probes every candidate for real:

- **Telegram (MTProto)** — it opens a proxy connection and talks to Telegram's own servers through
  it (obfuscated2 with `req_pq_multi`, and the fake-TLS digest when the proxy asks for it), so a
  proxy that answers only half the handshake is not counted.
- **browsers (socks5/socks4/http)** — an HTTPS request through the proxy; an http proxy that does not
  pass `CONNECT` is dropped, because HTTPS does not work through it.

What survives is the list, with the round-trip time and the country of each one.

- **search** looks for the numbers in the `tg` / `web` row: that many MTProto proxies for Telegram
  and that many socks5/http proxies for browsers, in under half a minute.
- **check** probes the list again and keeps what still works.
- the kind chip filters all → Telegram → browser; the tick leaves only the working ones.
- tap a row to copy it: `mtproto` rows give a `tg://` link to paste into Telegram, `socks5` rows give
  `host:port` for Telegram's or Firefox's proxy settings.
- the lock keeps a proxy through the next search, even when a fresh search would drop it.
- the sources screen (the `sources ›` line) shows which sites answered and how many proxies each
  gave, switches a site off or deletes it, and adds a list of your own by URL.

## What it needs and where it writes

`python`, `python-cryptography` (the fake-TLS digest) and `curl` (fetching the lists and the browser
probe); `coreutils` for the few shell steps that write the finder out.

- `~/.cache/proxy-radar/tgproxy.py` — the finder, rewritten from `app.owl` on every run.
- `~/.cache/tgproxy` — the list it found, the addresses and countries it cached, and the ones it
  found dead (so the next search skips them for a while).
- `~/.config/tgproxy` — the locks and the sources you switched off or added.

No account and no server of ours: the phone talks to the sites that publish the lists, to the proxies
themselves, to `api.ipify.org` to check that a browser proxy really carries traffic, and to
`ipinfo.io` for the country of a proxy address. The search sends nothing about you, and no token is
used anywhere. Once you use a public proxy, though, what you send through it passes a stranger's
server: use them for what is blocked, not for logins or anything private.

An empty list means the first search has not finished yet: it takes up to half a minute on first
open, and the app says so while it runs.
