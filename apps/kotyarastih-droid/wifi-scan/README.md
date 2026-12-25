# Wi-Fi scan

Scans the Wi-Fi network the phone is connected to and draws it as a hierarchy: the
internet/provider wall, the upstream router and its clients, then every downstream router
and the devices behind it.

- **On a tap only:** nothing is scanned automatically, and only the Wi-Fi network the phone
  is on is scanned. Mobile data never is. Pull down or tap **scan** to start.
- **One network at a time:** the scan follows the WAN address of the router it finds, but
  it only tells you when there is a network further up. It scans that network only after
  you confirm, up to 4 networks further up.
- **Automatic discovery:** finds hosts on the LAN with ICMP, TCP probes (web, SSH, RDP,
  Windows/SMB/WSD and common IoT ports), NetBIOS name service, mDNS, SSDP/UPnP, TLS/HTTP
  fingerprints and gateway roles.
- **Wall / provider:** the public IP lookup (`api.ipify.org`, falling back to
  `ifconfig.me`) and provider details from `ipwho.is` (ISP, ASN, city, reverse DNS) run
  only when you tap the wall card or its **refresh** button. It compares the public IP
  with the top router's WAN address. No data about the phone is uploaded.
- **Tap a device:** full TCP scan of ports 1–65535 with a live progress bar, current port
  and stage, banners, TLS certificate details and HTTP response information. The top
  router has its own button for this.
- **Port actions:** tap any open port for its possible actions — open HTTP/HTTPS in the
  browser, copy URLs, launch SSH in the terminal (root/admin), open RDP, copy MQTT or
  `IP:port`, with hints for Tuya local (needs local_key), YandexIO (needs device token)
  and SLZB.
- All text is translatable through the app's `strings` (English first, Russian too).
- Works on the local network through the launcher's Linux; needs `python`,
  `python-zeroconf`, `python-cryptography`, `iproute2` and `openssh`.

MAC addresses and OUI vendors are not available to an unprivileged Android/Linux
sandbox, so they are not collected.
