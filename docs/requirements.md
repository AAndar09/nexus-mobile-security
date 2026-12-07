# Requirements and scope

**Status:** reference design complete; baseline deployment documented; offline simulation implemented. Requirements describe the reference system, not proof of live acceptance.

## Problem and goals

Provide dependable, low-cost DNS filtering for a mobile device and a portable architecture for four specialist agents. Reuse existing infrastructure, preserve manual administration, and separate optional inference and coordination from DNS.

## Functional requirements

| ID | Requirement | Scope | Acceptance reference |
| --- | --- | --- | --- |
| FR-01 | Resolve permitted domains using Pi-hole | Baseline | B01, B02 |
| FR-02 | Block and unblock a chosen domain using manual controls | Baseline | B03 |
| FR-03 | Inspect DNS activity and diagnose failures | Baseline | B04, B05 |
| FR-04 | Export configuration and recover DNS settings | Baseline | B06, B07 |
| FR-05 | Use filtering off the LAN through a private tunnel | Optional | E01 |
| FR-06 | Provide a second DNS resolver with equivalent policies | Optional | E02 |
| FR-07 | Control filtering using natural-language requests | Guardian: typed commands in lab; natural language in live design | L01-L03; A01, A02 |
| FR-08 | Diagnose failures and perform narrowly scoped repairs | Mechanic: simulated recovery in lab | L04, L07; A03, A04 |
| FR-09 | Identify potential ad domains and propose rules | Hunter: synthetic catalogue in lab | L05; A05 |
| FR-10 | Route tasks among agents and available resources | Commander: local dispatcher in lab | L06, L07; A06, A07 |

## Non-functional requirements

| ID | Requirement / design target | Verification |
| --- | --- | --- |
| NFR-01 | No new mandatory service, model or purchase for baseline | Review dependencies and deployment |
| NFR-02 | DNS continues when phone or AI/control plane is offline | B02; A07 in live integration; lab L06 |
| NFR-03 | No public DNS, SSH or admin exposure | B08 and threat review |
| NFR-04 | Credentials and identifiable browsing history excluded from Git | Repository review, B09 |
| NFR-05 | Changes are reversible; restore previous policy after failed test | B03, B06, B07 |
| NFR-06 | Live actions require authentication, policy checks and audit records | A01-A07 |
| NFR-07 | Model calls are optional, bounded by a spend limit and never in DNS critical path | A07 |
| NFR-08 | A fresh operator can follow the documentation without access to the author's network | Reproduction review; pending independent trial |

## Non-goals

No custom phone hardware, OS replacement, root privileges, packet interception, TLS interception, mandatory paid APIs, or live autonomous agent service in this release. No guarantee of blocking every advertisement, endpoint protection or uninterrupted service. No workplace or third-party traffic monitoring without consent and authority.

See [validation](validation.md) for procedures and status.
