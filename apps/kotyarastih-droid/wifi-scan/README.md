# Wi-Fi scan

Scans the local Wi-Fi network and draws it as a hierarchy: internet/provider wall, the
upstream router and its clients, then every downstream router and the devices behind it.

- **Automatic discovery:** finds hosts on the LAN with ICMP, TCP probes (web, SSH, RDP,
  Windows/SMB/WSD and common IoT ports), NetBIOS name service, mDNS, SSDP/UPnP, TLS/HTTP
  fingerprints and gateway roles. Routers are followed upwards while their WAN address is
  private (up to 4 levels).
- **Wall / provider:** shows the public IP (via `api.ipify.org`, falling back to
  `ifconfig.me`), compares it with the top router's WAN address, and adds ISP/ASN/city
  and reverse DNS from `ipwho.is` and DNS. No data about the phone is uploaded.
- **Tap a device:** full TCP scan of ports 1–65535 with a live progress bar, current port
  and stage, banners, TLS certificate details and HTTP response information. Tapping the
  wall card also full-scans the top router.
- **Port actions:** tap any open port for its possible actions — open HTTP/HTTPS in the
  browser, copy URLs, launch SSH in the terminal (root/admin), open RDP, copy MQTT or
  `IP:port`, with hints for Tuya local (needs local_key), YandexIO (needs device token)
  and SLZB.
- Works on the local network through the launcher's Linux; needs `python`,
  `python-zeroconf`, `python-cryptography`, `iproute2` and `openssh`.

MAC addresses and OUI vendors are not available to an unprivileged Android/Linux
sandbox, so they are not collected.
