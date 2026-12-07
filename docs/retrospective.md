# Engineering retrospective

## Scope of the case study

This retrospective describes the completed architecture and offline reference lab. The four-device topology is an illustrative reference deployment, not a record of four independently verified live devices. The operator confirmed that Pi-hole already ran on a Raspberry Pi 3B; no historical timings, incidents, performance numbers, deployment dates or live test results have been reconstructed.

## Context and objective

The starting point was a functioning DNS-based filtering service, not a greenfield smartphone. The objective was to make the Android device a control surface for a distributed personal security system: conversational website filtering, adaptive advertising discovery and controlled diagnostics and repair. The existing service was the baseline to preserve. A custom handset and a replacement filtering engine would have introduced unnecessary hardware, driver, power-management and software maintenance work.

## Approach

The design was decomposed into the data plane, control plane, inference plane and client. Pi-hole was retained as the data plane; all four agent roles were modelled as explicit permission profiles with a shared dispatcher. DNS was separated from AI inference so that an unavailable model could not prevent a normal lookup. The Samsung S10+ was selected as the reference control surface without requiring root. The Pi 4 4 GB was assigned coordination and operational state; the Pi 5 8 GB was selected as the independent inference tier. Hardware identities were abstracted behind role-specific interfaces, enabling substitutions or consolidation.

The agent interaction model was exercised in an offline lab using synthetic DNS rules, a simulated service state and a curated example domain catalogue. Guardian handled rule proposals and approvals, Mechanic handled a bounded recovery attempt, Hunter produced candidate classifications and Commander routed typed requests. This provided concrete behaviour and regression tests without contacting the existing resolver or purchasing compute. The lab intentionally omitted live credentials, SSH execution, a language-model dependency and permanent policy changes on a real network.

## Engineering decisions and trade-offs

| Decision | Alternative considered | Rationale and consequence |
| --- | --- | --- |
| Retain Pi-hole on Sentinel | Build a custom DNS blocker | Reuse mature filtering and administration; accept domain-level limitations |
| Separate control and inference | Run all services on one small Pi | Isolate resource spikes and reduce DNS blast radius; introduce coordination complexity |
| Four roles, shared inference | Four model processes | Lower memory pressure and consistent policy enforcement; queue concurrent work |
| Deterministic action executor | Give AI direct shell/API access | Predictable validation and audit; require adapters and explicit policy |
| Stock Android client | Root or develop a custom handset | Reduce device-specific risk and cost; limit deep OS repair |
| Local-first inference | Cloud-first or cloud-only | Minimise private data transfer and usage fees; accept lower model throughput |
| On-demand compute | Run every device continuously | Preserve existing utility and budget; accept model startup and offline unavailability |

See [ADRs](adr/README.md) for detailed decision records and [costs](costs.md) for scenario estimates.

## Outcomes and lessons

The completed design defines how independent components interact, how a reader reproduces the baseline and agent lab, and what checks must pass before live integration. The lab exercises agent routing and safe simulated outcomes; the repository checks validate its documentation and examples. The design does not claim an empirically measured ad-block rate, phone performance improvement, repair rate or energy saving. Those are outcomes for a real acceptance exercise.

The key engineering lesson was that the marginal benefit of an AI feature must justify its operational complexity. Pi-hole handles the majority of filtering without an LLM. A local model should assist with interpretation and classification, while an authenticated deterministic layer owns changes. Further integration is only useful when the existing manual workflow no longer meets the operator's needs.

## Remaining validation and transferability

A fresh operator can reproduce the baseline on supported hardware and run the reference lab without the author's network. Full device integration requires implementing and testing the [interface contract](interface-contract.md), collecting version-specific evidence, and executing the [acceptance checks](validation.md). The [reference deployment](reference-deployment.md) specifies substitution criteria, network boundaries and setup recipes. An independent walkthrough and live security review remain outstanding.
