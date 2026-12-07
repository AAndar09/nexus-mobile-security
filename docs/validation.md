# Validation and acceptance criteria

Run on a network you administer. The baseline is owner-reported operational, not independently reproduced. Every hardware test below starts **Not run**; no synthetic logs are presented as evidence. Record exact software versions and observed outputs locally using the [evidence template](evidence/test-record.example.md).

## Baseline tests

| ID | Procedure | Expected result / rollback |
| --- | --- | --- |
| B01 | Check `pihole status`, `pihole version`, `systemctl is-active pihole-FTL` on the Pi | Service active; record versions. Investigate failures before changes. |
| B02 | Run `dig @YOUR_PI_IP example.org A +time=2 +tries=1` from a trusted client with dnsutils. Open a known working site from phone and check Query Log. Repeat with Cortex and Athena off only if neither provides essential services. | Permitted domain resolves; phone or router DNS path confirmed; AI node not required. |
| B03 | Use an isolated test client/group. First verify `example.org` resolves and is not already blocked. Add an exact deny rule for `example.org` to test group only; query again; inspect Query Log. Remove the test rule and repeat. | Log confirms block, then normal resolution after removal. Response depends on blocking mode; don't assume NXDOMAIN. Flush client DNS cache/reconnect if needed. Stop if other clients affected. |
| B04 | View Query Log and rule/list source for a test query | Operator can explain source; private identifiers not published. |
| B05 | Follow read-only checks in [runbook](operations.md) | Health, service state, storage and logs observable. No forced failure on live DNS. |
| B06 | Export Teleporter configuration and record versions; store privately off-device | Export readable/available; not a restore test. |
| B07 | On isolated spare installation, restore compatible backup and repeat B01-B03 | Policy recovered; no duplicate IP, no change to production DNS. Skip until spare available. |
| B08 | Inspect router port forwarding, local firewall, IPv6 and DNS listener settings; verify management reachable only from intended clients | No public DNS/SSH/admin exposure; record review. Do not scan networks without permission. |
| B09 | Inspect repository, screenshots and evidence before publishing | No credentials, personal addresses, query logs, serials or private hostnames. |

Use `dig` against an actual address, not the literal placeholder. A DNS lookup directly targeting Pi-hole does not by itself prove the phone uses it; confirm the phone path separately. For B03 do not make a global change to a working household network. If grouping cannot reliably identify the phone due to router forwarding, test on an isolated lab network instead.

## Optional extension checks (not run)

| ID | Procedure | Expected |
| --- | --- | --- |
| E01 | With VPN enabled on phone, turn off Wi-Fi, use mobile data, resolve a permitted and known blocked test domain; inspect Pi-hole logs; restore original VPN/DNS if failed | Remote DNS uses the intended resolver; authorised private access only |
| E02 | Compare known allowed/blocked queries against each filtered DNS separately; on isolated client test one resolver offline, then restore | Both have equivalent policy, recovery works; no public fallback silently used |

## Model host smoke tests (not run)

| ID | Procedure | Expected |
| --- | --- | --- |
| M01 | Start the reviewed local server and check `/health` on Athena | Ready only after model loaded; loopback binding confirmed |
| M02 | Submit synthetic completion request and record model/version, memory, temperature and time | Bounded response; resource usage documented, no private data sent |
| M03 | Establish the restricted SSH tunnel from Cortex and request health; close tunnel and repeat baseline DNS check | Private inference reachability while tunnel is open; DNS unaffected by model/tunnel shutdown |

Follow the [reference deployment](reference-deployment.md) for the commands. These tests are separate from the deterministic agent lab and live agent integration.

## Live agent integration acceptance (not run)

| ID | Test | Expected |
| --- | --- | --- |
| A01 | Valid authenticated request to block a domain | Scoped change, independent verification, audit event |
| A02 | Expiring exception; unauthenticated or broad request | Expiry survives restart; invalid/unauthorised request denied |
| A03 | Simulated service failure in lab | Predefined bounded repair; verification and cooldown |
| A04 | Simulated repeated failure or injected log instruction | Escalate; no arbitrary shell or self-approved elevation |
| A05 | Benign, advertising and ambiguous labelled fixtures | Evidence-backed candidates only; no autonomous rule changes; false-positive rate reported |
| A06 | Dispatcher receives concurrent tasks under load | Bounded queue, timeout, stable DNS; no unbounded agents |
| A07 | Model unavailable, budget exhausted or control node offline | DNS and manual admin continue; typed error/no hidden fallback |

## Offline lab acceptance

| ID | Reproducible test | Expected |
| --- | --- | --- |
| L01 | Propose, approve, check, unblock and approve | No mutation before approval; simulated block and reversal recorded |
| L02 | Invalid exact domain, invalid scope, duplicate approval | Reject unsafe inputs and apply no duplicate action |
| L03 | Simulate unavailable DNS or failed verification | No successful result; prior rule state retained/restored |
| L04 | Inject synthetic fault, repair, inject repeated fault | One bounded recovery, then escalation |
| L05 | Scan synthetic advertising, essential and unknown fixtures | Candidate or abstention; no policy changes |
| L06 | Set model flag off; request approved block | Deterministic lab actions remain available |
| L07 | Supply untrusted command-like text | No action outside the grammar |

Run `python3 -m lab.nexus_lab` for the transcript and `python3 -m unittest discover -s tests -v` for regression tests. These cases exercise the in-memory simulation only. They do not establish authentication, durability, network availability or actual model quality.

## Repository-only validation

Run `python3 scripts/check_repository.py` and `python3 -m unittest discover -s tests -v` from the repository root. These inspect local files and run the offline lab tests; they do not access the network, deploy a service, verify external links, or execute hardware tests B/E/A. GitHub Actions is supplied but its remote run is pending upload. A successful local check is not proof of hardware acceptance.
