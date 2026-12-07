# Optional extensions

**Status: not deployed or tested by this repository.** Skip all sections if the baseline already meets your needs. Each extension should be evaluated independently with a rollback plan.

## Remote filtering: Tailscale

Use the official [Pi-hole on Raspberry Pi guide](https://tailscale.com/docs/solutions/block-ads-all-devices-anywhere-using-raspberry-pi) and [DNS reference](https://tailscale.com/docs/reference/dns-in-tailscale). This adds an authenticated private overlay, not a public DNS service.

1. Install the official Tailscale Android app and enroll the phone and Pi using the documented installation method for the Pi's OS. Review account and access settings; use MFA where available.
2. On the Pi, initialise Tailscale with `sudo tailscale up --accept-dns=false` so the DNS host does not consume its own tailnet resolver settings. For existing Tailscale configuration, review its flags before changing them. Obtain its overlay address with `tailscale ip -4`.
3. Restrict tailnet access so authorised clients can reach TCP/UDP 53 and only administrators can reach SSH/admin. Ensure host/router firewall denies public and other untrusted networks before changing listeners. Pi-hole must listen on the overlay; the upstream guide uses Permit all origins, which broadens listeners and is only appropriate with verified firewall restrictions. Do not enable it blindly. Retain local recovery access.
4. In Tailscale admin DNS settings, add the Pi's overlay address as a global nameserver and enable Override DNS servers only after confirming all intended devices can reach it; this is tailnet-wide. Account for other encrypted DNS settings and any existing Android VPN. Android normally supports one active VPN per user/profile.
5. Test E01 in [validation](validation.md). If resolution fails, revert the tailnet DNS override first, then restore prior listener and access settings. Disconnecting may also restore original mobile DNS and remove Pi-hole filtering. Do not disable key expiry casually; lost devices must be revoked.

## Secondary Pi-hole on a separate host

Optional only if outages justify it. Follow [fresh deployment](deployment.md) on a compatible spare host (for example the Pi 4B if capacity permits) with a different reserved IP and hostname. Keep DHCP on the existing router. Import reviewed compatible Teleporter settings or configure equivalent groups and lists manually; do not clone IPs, credentials or node-specific settings blindly. Test E02 before advertising both DNS addresses. Clients may query either resolver, so the second is not necessarily a standby. Back up both. Consider [Nebula Sync](https://github.com/lovelaze/nebula-sync) for Pi-hole v6 after reviewing its permissions and version support; initially avoid adding another service solely for automatic synchronization. Revert by removing the second DNS advertisement, renewing leases and verifying primary-only service.

## Browser and phone controls

Firefox for Android with a supported content blocker such as [uBlock Origin](https://github.com/gorhill/uBlock) may cover browser content that DNS cannot. Install from trusted sources and test compatibility. Per-app network restrictions require Android capabilities beyond Pi-hole; a VPN-based firewall can conflict with Tailscale. No root or TLS interception is required or recommended here.

Termux can provide a local shell/SSH client for experiments; see [official project](https://github.com/termux/termux-app). Keep the authoritative DNS and long-running services on the Pis due to Android lifecycle constraints. The [distributed reference setup](reference-deployment.md) includes the phone-accessible offline lab and optional model-host recipe. Native app integration and live agent services require separate implementation.
