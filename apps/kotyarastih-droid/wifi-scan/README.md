# Wi-Fi scan

Scans **only the Wi-Fi network this phone is connected to** and draws its devices as a
hierarchy: the local Wi-Fi network, its router and clients, plus any upstream networks
you explicitly agree to scan.

- **Tap to scan:** no network scan runs automatically. Tapping **Scan Wi-Fi network**
  probes only the phone's current Wi-Fi interface (`wl*`); mobile data (`rmnet*`) and
  non-Wi-Fi interfaces are never scanned. It finds hosts with ICMP/TCP probes, NetBIOS,
  mDNS, SSDP/UPnP, TLS/HTTP fingerprints and gateway roles.
- **Upstream networks ask first:** when the router's WAN address is inside another
  private subnet, the app shows an **Upstream network found** card with that address.
  Nothing upstream is scanned until you tap **Scan upstream network**; each further hop
  asks again, and at most four networks are followed. Tapping **Not now** dismisses it.
- **Wall / provider on tap only:** public IP, ISP/ASN/city and reverse DNS are looked up
  via `ipwho.is` only when you tap **Check public IP & provider (ipwho.is)**. Normal
  scans and opening the app make no public-IP request; the card says so until you tap.
  The result is compared with the top router's WAN IP and cached locally for displaying.
  Apart from that explicit `ipwho.is` request, no data about the phone is uploaded.
- **Tap a device:** full TCP scan of ports 1–65535 with a live progress bar, current port
  and stage, banners, TLS certificate details and HTTP response information. Opening
  the wall card also offers a full scan of the top router.
- **Port actions:** open HTTP/HTTPS in the browser, copy URLs, launch SSH in the terminal
  (root/admin), open RDP, copy MQTT or `IP:port`, with hints for Tuya local (needs
  `local_key`), YandexIO (needs device token) and SLZB.
- **Optional traffic sniffer:** the Sniffer button runs for 30 seconds on tap through a
  configured Home Assistant instance (`~/.config/homeassistant/url` and `token`; it calls
  `shell_command.iot_sniff` and reads `sensor.iot_sniff_last`). It is never started
  automatically.
- **Requirements:** `python`, `python-zeroconf`, `python-cryptography`, `iproute2` and
  `openssh`. The scanner and sniffer scripts are bundled inside `app.owl`, extracted to
  `~/.local/share/omalauncher-wifi-scan` with a SHA-256 check; temporary results and
  the local cache live in `~/.cache/omalauncher-wifi-scan`.

MAC addresses and vendors appear only when a device advertises its MAC over mDNS; the
Linux sandbox cannot read ARP/MAC tables directly.

All visible text is localized in `strings` (English and Russian).
