# Operations and recovery runbook

Applies to the baseline Pi-hole deployment. Live actions are manual; the offline agent lab simulates selected decisions without modifying a live service. Record incident time, affected client, version, change, result and rollback privately. Confirm scope before changing shared DNS.

## Routine checks

| Cadence (suggested) | Check |
| --- | --- |
| After a change | Resolve a permitted domain, inspect blocking and check affected clients |
| Weekly | FTL health, storage, temperatures if available, gravity/list update results |
| Monthly | Review updates and backup recovery procedure; verify admin access |
| After router/ISP changes | Verify IPv4/IPv6 client DNS and remote access if enabled |

Read-only commands on the Pi:

```sh
pihole status
pihole version
systemctl status pihole-FTL --no-pager
journalctl -u pihole-FTL -n 50 --no-pager
df -h /
free -h
uptime
```

Logs may contain private data. Review them locally and redact before sharing.

## Manual block and unblock

Use Domains in the v6 admin interface to add an exact deny entry. For a single-client test, create an isolated group, assign only the test client and rule, and review Default membership and existing policies. Do not unintentionally affect other clients. To undo, remove the specific deny entry you created. If a subscribed list blocks the same domain, a carefully scoped exact allow entry may be needed; inspect why it was blocked and remove that exception when no longer necessary. Avoid broad wildcards or permanent exceptions to threat lists. Query logs and the documented [Pi-hole CLI](https://docs.pi-hole.net/main/pihole-command/) can assist.

To update subscribed lists after reviewing list sources and scope, use the admin gravity update or `pihole -g`; do not blindly add thousands of untrusted lists. List updates may change behaviour. Record the source, date and test outcome.

## Incident: no DNS resolution

1. Determine whether one client or the entire LAN is affected. Check Wi-Fi, router and Pi power; use the Pi's known IP rather than a hostname for diagnosis.
2. From a trusted client with `dig`, substitute the actual Pi address: `dig @YOUR_PI_IP example.org A +time=2 +tries=1`. Compare a normal client lookup. Check TCP/UDP 53 access and the actual DNS settings.
3. On Pi, inspect FTL status, storage and logs. If FTL is confirmed failed, and you have authority and a recovery path, run `sudo systemctl restart pihole-FTL`. This briefly interrupts DNS; avoid restart loops.
4. Repeat the lookup and verify filtering is still active. If upstream DNS is failing, inspect its configuration and connectivity; do not create a forwarding loop.
5. If recovery fails, restore the previous client/router DNS settings (document any temporary bypass), use local console access, and escalate to the operator. No arbitrary package upgrades during diagnosis.

## Incident: a legitimate site is blocked

Find the exact domain in Query Log, determine whether the block comes from a custom rule or subscribed list, and check the assigned group. Undo the recent rule first. If necessary, allow only the required domain for the smallest relevant group and record a review/removal date. Test both the site and a known blocked domain. Restore the previous rule if the change does not help.

## Incident: broken or full SD card

Inspect disk use before deleting anything. Do not remove the database or logs blindly. Export configuration and copy required evidence to private storage; if storage is failing, preserve the original card. Prepare a spare SD card, reinstall a compatible Pi-hole version, restore Teleporter settings, verify service and then restore the reserved IP. Avoid two live devices with the same IP. Confirm the original device is offline before reusing its address.

## Backup and change control

Export a Teleporter backup before significant changes; save it encrypted outside the Pi and outside Git. Teleporter is a configuration export, not a full OS image or proof of recovery. Record the exact versions and review the import selections when restoring. Test restoration on an isolated spare installation before relying on it. Keep at least one previous known-good backup.

Schedule upgrades separately using the upstream version-specific guidance, record versions, verify tests and keep a rollback path. Do not enable unsupervised upgrades or repair scripts solely for this project. `pihole debug` may offer log upload: do not upload without reviewing sensitive content and authorising disclosure. Run upstream repair only after backup and diagnosis.

See [deployment](deployment.md), [validation](validation.md) and [security](security.md).
