# ADR 0001: Reuse Pi-hole on Pi 3B

Status: Accepted | Date: 2026-12-06

Context: The owner reports Pi-hole already running on a Pi 3B. DNS filtering is the immediate need.

Options: Keep the existing deployment; migrate to another Pi; build a new filtering engine.

Decision: Retain Pi-hole and its manual interface on the Pi 3B. Document adoption and fresh installation separately. Do not reinstall working infrastructure.

Consequences: Minimal cost and disruption; mature upstream filtering; no automatic per-app firewall or AI classification. DNS remains a single point of failure until a second resolver is deliberately configured. Revisit only if measurements or availability needs justify it.
