# proxy radar

Working proxies for Telegram and for the browser, on the phone itself.

The app is the front end of the `tgproxy` helper: it asks it for a list, and the helper walks about
twenty sites that publish proxy lists and probes every candidate for real. For Telegram it opens a
proxy connection and talks to Telegram's own servers through it (obfuscated2, with the fake-TLS
digest when a proxy wants it), so a proxy that answers only half the handshake is not counted. For
the browser it makes an HTTPS request through the proxy. The list on screen is what survived,
with the round-trip time and the country of each one.

- **search** looks for the numbers in the `tg` / `web` row: that many MTProto proxies for Telegram
  and that many socks5/http proxies for browsers, up to half a minute.
- **check** probes the list again and keeps what still works.
- the kind chip filters all → Telegram → browser, the tick leaves only the working ones.
- a tap on a row copies it: `mtproto` rows give a `tg://` link to paste into Telegram, `socks5`
  rows give `host:port` for Telegram's or Firefox's proxy settings.
- the lock keeps a proxy through the next search, even when a fresh search would drop it.
- the sources screen (the `sources ›` line) shows which sites answered and how many proxies each
  gave; a site can be switched off or deleted, and a list of your own can be added by URL.

## What it needs

The `tgproxy` command in `PATH`; the app runs nothing else. Packages: `python`,
`python-cryptography` (the fake-TLS digest an MTProto proxy may ask for) and `curl` (fetching the
lists and the browser probe). The helper keeps its list in `~/.cache/tgproxy` and the locks and the
sources it knows in `~/.config/tgproxy`.

No account and no server of ours: the phone talks to the sites that publish the lists and to the
proxies themselves, and nothing is sent anywhere else.
