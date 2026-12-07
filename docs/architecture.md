# System architecture

## Reference topology

The architecture was divided into four replaceable logical nodes. The example devices are a Samsung Galaxy S10+, Raspberry Pi 3B, Pi 4B 4 GB and Pi 5 8 GB. Only the Pi-hole service on the Pi 3B is owner-confirmed operational; the topology describes the completed design rather than measured as-built inventory.

```mermaid
flowchart LR
    User((Operator)) --> N[Nexus / Android client]
    N -->|DNS over trusted LAN or overlay| S[Sentinel / Pi-hole]
    S -->|Permitted lookups| R[Upstream DNS]
    N -->|HTTPS web content| W[Internet services]
    N -->|Manual admin| S
    N -.->|Authenticated private control| C[Cortex / controller]
    C -.->|Scoped API and repair adapter| S
    C -.->|Redacted inference requests| A[Athena / model host]
```

Solid arrows are the baseline design; dashed arrows are the additional reference integration. Pi-hole is a resolver/filter, not a proxy. Advertising and essential content can share a domain.

## Logical containers and agent placement

```mermaid
flowchart TB
    subgraph Phone[Nexus - mobile trust zone]
        U[Commander interface]
    end
    subgraph Control[Cortex - control zone]
        D[Commander dispatcher and authentication]
        G[Guardian handler]
        M[Mechanic handler]
        H[Hunter handler]
        P[Deterministic policy executor]
        DB[(Local task and audit store)]
        D --> G & M & H
        G & M --> P
        H -->|Proposal only| P
        P --> DB
    end
    subgraph DNS[Sentinel - DNS zone]
        F[Pi-hole FTL]
        ADM[Management API]
    end
    subgraph Inference[Athena - inference zone]
        L[Local model server]
        Q[Analysis worker]
    end
    U --> D
    U --> F
    P --> ADM
    P -.->|Bounded repair adapter| F
    H --> Q
    Q --> L
    D -.->|Optional bounded requests| L
```

Guardian's handler belongs to the control plane, with filtering enforcement on Sentinel. Commander is accessible from Nexus, with dispatch on Cortex. Hunter's CPU-heavy analysis and shared inference may run on Athena, but the review queue remains on Cortex. This separation keeps credentials and policy mutations out of the model server. The offline lab models these roles inside one process, not across the network.

## Deployment and hardware substitution

| Logical node | Reference device | Capability needed | Suitable alternatives |
| --- | --- | --- | --- |
| Sentinel | Pi 3B, 1 GB | Supported OS, stable IP, 512 MB+ RAM per Pi-hole guidance, dependable storage | Other Pi, low-power Linux box, VM |
| Cortex | Pi 4B, 4 GB | Python 3.10+ for lab, supported OS, persistent storage for a live controller | Pi 5, Linux PC, VM |
| Athena | Pi 5, 8 GB | Enough RAM for model plus context and OS, sustained cooling, adequate power | Pi 4 with small model, x86 mini PC, workstation, opt-in hosted model |
| Nexus | Galaxy S10+ | Browser or SSH client; compatible Android for optional apps | Other Android phone, tablet, laptop |

Keep the node names in private configuration, not program logic. The exact board, RAM, OS, IP address, model, inference provider and upstream resolver are deployment parameters. Nodes can be consolidated or separated according to load and security boundaries; never assume RAM or CPU is automatically pooled across devices.

## Interfaces and failure isolation

| Path | Interface | If unavailable |
| --- | --- | --- |
| Client to DNS | TCP/UDP 53, trusted LAN or private overlay | Restore known-good DNS or use a separately verified filtered resolver |
| Operator to DNS admin | Configured private web UI; restricted SSH | Use local recovery access |
| Nexus to Cortex | SSH for lab; authenticated HTTPS for integrated service | Manual Pi-hole administration remains available |
| Cortex to Sentinel | Version-matched Pi-hole API; separately scoped repair adapter | Reject changes; keep existing DNS policy |
| Cortex to Athena | Model API over loopback SSH tunnel in smoke test; authenticated private transport in integration | Deterministic commands work; analysis reports unavailable |
| Athena to cloud provider | Optional outbound TLS with explicit policy | Local or deterministic path; no silent fallback |

The router, upstream resolver and power supply remain shared failure domains. DNS is independent of the controller and inference tier. If a second resolver is introduced, clients may query either; synchronize policy deliberately. No public port forwarding is needed. Check IPv4 and IPv6 DNS advertisements and avoid an unfiltered fallback unless an emergency bypass is explicitly authorised and reversed.

## Data classification

| Data | Classification | Handling |
| --- | --- | --- |
| Query history, device identifiers | Private | Local, minimal retention, redacted evidence |
| Credentials, API keys, SSH keys | Secret | Adapter-local store; never Git or model input |
| Public list sources, sample rules | Public / internal | Review and version metadata; generic examples only |
| Agent tasks, approvals, audit trail | Private | Persistent controller store in live integration; synthetic in lab |
| Model prompts | Potentially private | Local-first, bounded, explicitly approved cloud transfer |

The complete policy flow requires server-authenticated identity, scoped proposal, independent approval, validated action, verification, audit, expiry reconciliation and safe rollback. Model text is untrusted data, not an executable command. See [security](security.md), [agent design](agents.md) and [interface contract](interface-contract.md).
