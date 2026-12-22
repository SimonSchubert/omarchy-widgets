# Wi-Fi scan

Scans the local Wi-Fi network and draws it as a hierarchy: internet/provider wall, the
upstream router and its clients, then every downstream router and the devices behind it.

- **Automatic scan:** finds hosts on the LAN, probes a curated set of TCP ports, and
  identifies devices with mDNS, TLS certificates, HTTP titles, SSDP/UPnP and gateway
  roles. Routers are followed upwards while their WAN address is private (up to 4 levels).
- **Wall / provider:** shows the public IP (via `api.ipify.org`, falling back to
  `ifconfig.me`), compares it with the top router's WAN address, and adds ISP/ASN/city
  and reverse DNS from `ipwho.is` and DNS. No data about the phone is uploaded.
- **Tap a device:** full TCP scan of ports 1–65535 for that device, with banners, TLS
  certificate details and HTTP response information. Tapping the wall card also
  full-scans the top router.
- Works on the local network through the launcher's Linux; needs `python`,
  `python-zeroconf`, `python-cryptography` and `iproute2`.

MAC addresses and OUI vendors are not available to an unprivileged Android/Linux
sandbox, so they are not collected.
