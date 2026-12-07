# ADR 0003: Separate agent control and inference from DNS

Status: Accepted (design) | Recorded: 2026-12-06

Context: A model or agent can fail, overload hardware or issue an unsafe request. DNS availability matters more than inference availability.

Options: Run everything on the DNS host; run each agent as an independent model; separate the data, control and inference planes.

Decision: Assign Pi-hole to Sentinel (Pi 3B), agent coordination and state to Cortex (Pi 4B 4 GB), and shared model workloads to Athena (Pi 5 8 GB). Expose the interface through Nexus (S10+). Use logical roles and configured interfaces rather than board-specific application code. Keep inference off the DNS request path and constrain changes with an independent policy executor.

Consequences: Isolates compute load and privilege, but requires coordination, secure communication and availability checks. The offline lab exercises these responsibilities inside one process. Validate isolation and failure modes on real devices before integrating a live controller.
