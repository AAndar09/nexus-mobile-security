# Baseline deployment guide

**Reference target:** Pi-hole v6, supported Raspberry Pi OS, Android client. Existing versions are unknown. The commands are derived from upstream documentation; this guide has not been executed on the author's devices. For v5 or another version, consult its matching documentation and plan an upgrade separately.

## Prerequisites

A supported Linux host such as the reference Raspberry Pi 3B, compatible power supply, storage, trusted home router, another client for administration and local console access if remote access fails. Pi-hole recommends at least 512 MB RAM and 2 GB free storage. No control or inference node, AI service or cloud credentials are needed for the baseline. The reference Pi 4B 4 GB and Pi 5 8 GB are described in the [distributed setup](reference-deployment.md).

Before making changes, privately record the router's DHCP/DNS settings, upstream DNS, LAN subnet, Pi-hole address, OS and version. Copy [inventory example](../examples/inventory.example.json) to `inventory.local.json` and replace the example values locally. The documentation addresses use TEST-NET ranges; they are not usable LAN values.

## Path A — adopt an existing installation (recommended)

Leave the running service unchanged. From a trusted SSH client, substituting your real username and address:

```sh
ssh YOUR_USER@YOUR_PI_IP
```

On the Pi:

```sh
cat /etc/os-release
uname -m
free -h
df -h /
pihole version
pihole status
systemctl is-active pihole-FTL
ip -brief address
```

Check that the existing admin interface opens at `http://YOUR_PI_IP/admin/` (or the configured HTTPS address/port). Prefer trusted HTTPS where configured. Never expose the admin page publicly. Export a private configuration backup using the installed version's Teleporter feature (usually under Settings), and record the previous router settings. Do not export or upload live query logs. Follow [validation](validation.md) before optional changes.

## Path B — fresh install on a spare or new SD card

Do not overwrite an operational Pi's SD card. Use Raspberry Pi Imager to install a currently supported Raspberry Pi OS Lite release compatible with the selected Pi (Pi 3B in the reference deployment). For non-Pi hardware use the appropriate supported OS installation method. Configure a unique hostname, non-default username, strong credentials and SSH public-key authentication if remote administration is required. Keep local recovery access. Connect Ethernet where practical.

In the router DHCP settings, reserve the Pi's current LAN address for its interface. Alternatively use a properly configured static address outside the dynamic pool. Do not create duplicate addresses. Verify the Pi reboots with the intended address before proceeding.

On the fresh Pi:

```sh
sudo apt update
sudo apt upgrade
sudo apt install curl dnsutils
curl --fail --silent --show-error --location https://install.pi-hole.net --output basic-install.sh
less basic-install.sh
```

Review the downloaded official installer and its upstream instructions; only proceed if trusted. The installer fetches additional dependencies; reviewing this file alone is not a full supply-chain audit.

```sh
sudo bash basic-install.sh
```

Choose the correct interface and fixed address, a trusted upstream DNS resolver, the default or another reviewed blocklist, the admin web interface, and an appropriate query logging/privacy setting. Leave DHCP on the existing router unless you have a separate migration plan; do not run competing DHCP servers. Record the actual choices privately. Set an admin password interactively for v6:

```sh
pihole setpassword
pihole status
pihole version
```

Access the admin dashboard from a trusted client. Check FTL status and the configured upstream resolver before modifying any other device. Follow the official [installation](https://docs.pi-hole.net/main/basic-install/) and [post-install](https://docs.pi-hole.net/main/post-install/) references if your version differs.

## Configure the Samsung S10+ or another compatible client

Start with a single test device, not a household-wide DNS change. The preferred long-term method is configuring DHCP on the router to advertise Pi-hole. For a temporary Wi-Fi client test, Samsung One UI menus vary by Android version: open Settings > Connections > Wi-Fi, tap the connected network's settings, expand advanced options and inspect IP settings. If a static-IP form is the only way to set DNS, use a reserved or otherwise unused address, correct subnet prefix and gateway; record the original DHCP setting first. Set both DNS fields to authorised filtered resolvers if supported; do not silently add an unfiltered public secondary. If unsure about addressing, use a spare test network or router client-specific DHCP instead.

Android Private DNS and browser Secure DNS may bypass Pi-hole. For the isolated LAN test, inspect Settings > Connections > More connection settings > Private DNS, and browser encrypted DNS settings. Temporarily select a compatible configuration (or turn off the separate resolver only for the test on a trusted LAN). Restore your previous privacy settings when leaving the test or configure a compatible private tunnel. Do not assume that Pi-hole serves DNS-over-TLS. Check IPv6 DNS advertisements if queries are not arriving.

Use the admin Query Log to confirm queries from the phone or its forwarding router; the observed client identity depends on network topology. DNS on mobile data is not covered by this LAN-only setup. See [optional remote access](extensions.md).

## Household deployment (optional)

Only after tests pass and with other users' consent, set the router's LAN DHCP DNS option to the Pi-hole address; do not confuse this with WAN DNS. Check any IPv6 router advertisements/DHCPv6 settings. Renew client leases or reconnect Wi-Fi. If the router cannot advertise a custom resolver, prefer per-client settings; switching DHCP servers is out of scope for the baseline. Never set Pi-hole's upstream to a router that forwards queries back to Pi-hole.

## Acceptance and rollback

Run the [baseline tests](validation.md). Save a local Teleporter export and record version, date and outcomes. On failure, restore the test client's DHCP and Private DNS/browser settings or the original router DNS and IPv6 advertisements, renew leases, and confirm normal resolution. Restore the previous Pi-hole rule or backup only if needed. Keep local console access and a known-good DNS configuration; a backup resolver may deliberately bypass filtering during an emergency, and that exception must be documented and reversed.
