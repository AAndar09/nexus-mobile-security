# Nexus | Distributed mobile security and AI architecture

A retrospective systems-engineering case study of a phone-first, distributed network security platform. Nexus combines a mobile control surface, Pi-hole DNS filtering, separated agent coordination and an independent local inference tier. The design prioritises existing infrastructure, least privilege, low operating costs and replaceable hardware.

**Release:** 0.2.0 · **Reference design:** complete · **Agent lab:** runnable offline · **Live deployment evidence:** limited to owner-reported Pi-hole operation.

> **Evidence and scope.** This is a retrospective of the completed reference design and reproducible software lab, using a four-device deployment scenario. The Pi 3B Pi-hole is the only live component confirmed by the owner. The other devices are assumed available for the reference configuration. The agent lab uses synthetic inputs and simulated effects, not a running AI-enabled phone or a live Pi-hole adapter. Hardware installation and integration results are not asserted. See the [evidence matrix](docs/evidence/README.md).

## Project overview

The project began with a functioning Pi-hole installation and the objective of making mobile filtering easier to manage without replacing reliable infrastructure. The design retained DNS as an independent service, introduced four narrowly scoped agents, and separated model inference from both policy enforcement and system recovery. The result is a modular reference architecture that scales from one Linux DNS host to a distributed system.

```mermaid
flowchart LR
    Phone[Android phone / Nexus] -->|DNS| DNS[Sentinel / Pi-hole]
    DNS -->|Permitted lookups| Internet[Upstream DNS]
    Phone -->|Manual administration| DNS
    Phone -.->|Authenticated control| Ops[Cortex / agent controller]
    Ops -.->|Validated policy actions| DNS
    Ops -.->|Bounded inference| AI[Athena / model server]
```

Solid edges show the baseline reference paths. Dashed edges show the complete design's additional integration paths, not verified live connections. HTTPS content flows directly to websites, not through Pi-hole.

## Reference deployment

| Logical node | Example hardware | Role |
| --- | --- | --- |
| Nexus | Samsung Galaxy S10+ | Mobile interface and Commander |
| Sentinel | Raspberry Pi 3 Model B, 1 GB | Pi-hole and Guardian's filtering backend |
| Cortex | Raspberry Pi 4 Model B, 4 GB | Agent control plane, Mechanic, policy and state |
| Athena | Raspberry Pi 5, 8 GB | Local inference and Hunter's analysis workloads |

Hardware is illustrative, not a dependency. Use supported Linux hardware, virtual machines or a mini PC in place of a Pi. The roles may share hosts, provided the critical DNS workload remains isolated from heavy AI processing. Android is the reference client; a browser or SSH client on another platform can also operate the lab.

## Agent design

| Agent | Responsibility | Control |
| --- | --- | --- |
| Commander | Accepts requests and delegates work | No direct DNS or shell privileges |
| Guardian | Block/unblock decisions and filtering explanations | Explicit scoped approval; deterministic executor |
| Mechanic | Diagnose faults and select bounded recovery procedures | Allowlisted repair only; verify and escalate |
| Hunter | Identify candidate ad/tracker domains | Evidence-backed proposals; no direct policy mutation |

Agents share one optional inference provider, not four continuously running language models. The offline lab demonstrates deterministic routing, domain validation, approval, simulated repair and candidate classification without any model downloads, external APIs or credentials.

## Reproduce the project

1. Read the [engineering retrospective](docs/retrospective.md) and [architecture](docs/architecture.md).
2. Adopt an existing Pi-hole or follow the [baseline deployment guide](docs/deployment.md). This path works with a single DNS node and a client.
3. Run the portable agent lab on any Python 3.10+ computer, including the Pi 4:

```sh
python3 -m lab.nexus_lab
python3 -m lab.nexus_lab --interactive
```

4. Follow the [distributed reference setup](docs/reference-deployment.md) for optional Pi 4 and Pi 5 components, a phone-based SSH interface and local inference smoke tests. The integration boundary is documented rather than presented as production agent software.
5. Record actual installation results using the [validation plan](docs/validation.md) and [evidence guide](docs/evidence/README.md).

## Documentation

| Area | Document |
| --- | --- |
| Case study | [Retrospective](docs/retrospective.md), [requirements](docs/requirements.md), [decision records](docs/adr/README.md) |
| Setup | [Baseline](docs/deployment.md), [distributed reference](docs/reference-deployment.md), [optional networking extensions](docs/extensions.md) |
| Design | [Architecture](docs/architecture.md), [agent design](docs/agents.md), [interface contract](docs/interface-contract.md) |
| Operations | [Runbook](docs/operations.md), [security and privacy](docs/security.md), [costs and capacity](docs/costs.md) |
| Verification | [Validation](docs/validation.md), [evidence](docs/evidence/README.md), [release gates](docs/roadmap.md) |
| Governance | [References](docs/references.md), [publishing](docs/publishing.md), [contributing](CONTRIBUTING.md), [security policy](SECURITY.md), [licence](LICENSE) |

## Quality checks

```sh
python3 scripts/check_repository.py
python3 -m unittest discover -s tests -v
```

These commands exercise the repository checker and deterministic lab using only Python's standard library. GitHub Actions runs them on pushes and pull requests without access to home infrastructure. The checks do not validate hardware, external links, a live Pi-hole API or LLM output quality.

## Constraints

DNS filtering cannot reliably remove first-party ads or enforce every application's traffic. The S10+ requires independent OS security assessment. No root, public DNS exposure, paid model subscription or additional hardware is required for the minimum deployment or the lab. Production AI integration requires separate authentication, durable scheduling, API adapter implementation and hardware acceptance tests.
