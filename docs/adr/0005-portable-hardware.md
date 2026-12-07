# ADR 0005: Use capability-based deployment roles

Status: Accepted (design) | Recorded: 2026-12-06

Context: The four example devices are available in the reference scenario, but readers may have different computers or smartphones. Hard-coded hardware dependencies would reduce reproducibility.

Options: Require exact board models; consolidate everything; define replaceable roles with capability and isolation requirements.

Decision: Name logical roles Sentinel, Cortex, Athena and Nexus. Specify CPU/RAM/storage, network reachability and security constraints by workload, not vendor. Keep private addresses, hardware details, model identity and credentials separate from application logic. Support a single-host minimum DNS deployment, an offline lab on any Python host, and a separated optional compute topology.

Consequences: Readers can reuse hardware and scale selectively. Equivalent functionality is not guaranteed by identical RAM alone; test OS support, service behaviour, power and model capacity. The reference devices remain consistent across diagrams, inventory and guides.
