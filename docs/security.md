# Security and privacy design

**Method:** STRIDE-inspired threat review for a personal home lab. This is a design assessment, not a penetration test, certification or assurance claim.

## Assets and trust boundaries

Availability of DNS, integrity of filtering policy, admin credentials, browsing history, phone and Pi data, optional API credits. Trust boundaries separate the client/LAN, DNS service, management interface, upstream resolver, optional VPN and agent/model services. A private LAN is not inherently trusted; a compromised client can still attack exposed services.

| ID | Threat (STRIDE category) | Control / recommended mitigation | Residual risk |
| --- | --- | --- | --- |
| T01 | Spoofed admin or stolen phone (S) | Unique credentials, screen lock, SSH keys, revocation, MFA for overlay | Compromised endpoint |
| T02 | Malicious blocklist or unauthorised DNS change (T) | Reviewed sources, scoped rules, backup, verify change, manual rollback | Legitimate domains may be blocked |
| T03 | Untraceable changes (R) | Private change log; live append-only audit with actor and outcome | Logs may be deleted by admin |
| T04 | DNS history or credentials disclosed (I) | Least logging, redaction, encrypted backups, Git exclusion, no raw logs to cloud | Upstream resolver observes permitted queries |
| T05 | Resolver exhaustion, power loss or SD failure (D) | Conservative workloads, recovery path, optional filtered secondary | Shared power/router failure |
| T06 | Public open resolver/admin exposure (E/D) | No WAN forwarding, host/router firewall, verify trusted scopes and IPv6 | Misconfigured networks |
| T07 | Phone bypasses filter via other DNS (T) | Inspect Private DNS, browser DNS, IPv6 and VPN; validate client path | Apps can use hard-coded IP/DoH |
| T08 | Agent prompt injection / excessive agency (T/E) | Model output treated as data; deterministic allowlisted tools, operator approval, no shell | Incorrect proposals and false positives |
| T09 | Compromised upstream dependency (T/E) | Official upstream sources, inspect installer, update policy, pin CI action SHA | Upstream software risk |
| T10 | Unpatched S10+ OS (E/I) | Verify patch level; isolate experimental device, avoid high-risk sensitive use | DNS filtering cannot patch Android |

## Baseline hardening checklist

- Restrict DNS port 53 TCP/UDP to intended LAN and, if configured, authenticated overlay clients. Restrict management ports to authorised admin devices. Never forward DNS or SSH to the public internet; check IPv6 exposure as well as IPv4.
- Use a unique admin password; SSH keys and non-root account. Verify a new key session and local access before disabling password login. Keep software on maintained versions and avoid unnecessary services.
- Protect the SD card and backups. Enable minimal Pi-hole query logging consistent with troubleshooting and set retention based on consent and purpose. Review actual settings; do not publish personal domains or identifiers.
- Use trusted HTTPS for management where configured. For remote access use an authenticated private network, narrow access rules and separate admin roles; do not rely on obscurity of a private address.
- Separate the optional AI host from DNS. Do not grant a model SSH keys, shell, root, unrestricted Pi-hole sessions or network scanning access. No interception of TLS or other people's traffic.

## Live action policy

Read-only diagnostics by default. Direct block/unblock requires verified operator identity, explicit scope and a valid domain. Removing a malware block, broad changes, reboot, package upgrade or persistent allow exception requires separate confirmation. Hunter can propose only; Mechanic uses predefined, bounded repair actions with cooldown and verification. A model may never override a deterministic policy or approve its own escalation. Credentials are held by the adapter and not included in model context. Use idempotency, expiry, rate limits and audited rollback. No AI call on the DNS query path.

## Privacy and limitations

DNS is metadata, not full URLs or content. Pi-hole cannot reliably remove first-party ads or identify every app. It does not provide malware immunity, secure an unsupported OS or replace endpoint patching. Verify Samsung's exact patch level and variant before using it as a sensitive daily-use device. A custom OS has its own risks and is not required or evaluated here. Cloud inference is opt-in; review provider retention and data terms before sending even redacted inputs.

The CLI lab has no network listener, credentials, privileged effects or actual authentication boundary. Its tests exercise policy concepts only; do not reuse it as a privileged service without implementing the live contract.

Reference: [OWASP Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), [OWASP Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), [Pi-hole prerequisites](https://docs.pi-hole.net/main/prerequisites/). See [reporting policy](../SECURITY.md).
