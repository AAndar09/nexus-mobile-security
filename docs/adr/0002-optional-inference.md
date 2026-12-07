# ADR 0002: Make inference optional and compute replaceable

Status: Accepted (design) | Recorded: 2026-12-06

Context: The reference inventory includes a Pi 4B 4 GB and Pi 5 8 GB, but the existing DNS service meets the immediate need. Additional computation, API use and maintenance must earn their cost.

Options: Run all hardware continuously; require cloud-first agents; use four local models; use deterministic handlers and one optional inference tier.

Decision: Separate the model host from the control plane. Use deterministic processing for rule management and bounded recovery, one shared model for ambiguous or computationally expensive tasks, and local-first, opt-in inference. The offline lab requires neither a model nor hardware purchase. The Pi 5 is an example host, not a hard requirement. Keep spare compute off or on demand unless a real workload justifies continuous operation.

Consequences: Lower baseline operating cost and risk, with trade-offs in model availability and startup time. A real model and API adapter require independent validation. See [cost analysis](../costs.md).
