# Distributed agent design

**Status:** completed role design and executable offline lab. The [lab](../lab/README.md) demonstrates the four agents using synthetic inputs and simulated effects. Live Pi-hole integration, natural-language LLM interpretation and real repairs are separate deployment work.

## Agent roles and authority

| Agent | Role | Allowed tool categories | Explicit exclusions |
| --- | --- | --- | --- |
| Guardian | Interpret filter requests, explain blocks | Read rules, propose scoped changes; executor applies confirmed user changes | No arbitrary shell, no unreviewed malware exceptions |
| Mechanic | Diagnose service and network failures | Read approved metrics, bounded predefined service recovery | No factory reset, deletion of user data, package upgrades without approval |
| Hunter | Find potential advertising domains | Read redacted query samples, correlate reviewed lists, propose candidate with rationale | No automatic blocking, no raw browsing logs to cloud |
| Commander | User interface and dispatch | Read task summaries, route jobs, request explicit approvals | Cannot elevate privileges or directly modify DNS |

All roles can share a single inference endpoint; separate identities, task state and tool allowlists provide separation. The lab uses deterministic handlers. In a live deployment they remain the safety-critical execution path. A language model is optional for interpreting ambiguous requests or summarising logs.

## Request lifecycle

```mermaid
sequenceDiagram
    actor User
    participant C as Commander
    participant G as Guardian
    participant P as Policy executor
    participant D as Pi-hole
    User->>C: Block example.org for 30 minutes
    C->>G: Typed request with actor and scope
    G->>P: Proposal and reason
    P-->>User: Confirm scope and expiry
    User->>P: Authenticated approval
    P->>D: Apply exact scoped rule
    D-->>P: Result
    P->>D: Verify effective rule
    P-->>User: Verified outcome and expiry
    Note over P,D: Durable scheduler removes only owned rule at expiry
```

If policy validation, authentication, Pi-hole API or verification fails, return a failure (not a success message). Store previous state and roll back if safe. At expiry remove only the managed rule; never remove unrelated manual rules. Use UTC timestamps, a persistent scheduler, restart reconciliation and idempotency keys.

## Hunter pipeline

Deduplicate domains and correlate with known advertising and threat lists locally. Treat raw DNS strings as untrusted. Unresolved candidates receive an evidence summary and confidence category; ambiguous cases remain unknown. A model cannot infer ad intent from a domain name alone. Require review and a scoped trial before adding a rule. Measure precision, false positives and breakage with labelled synthetic or consented data, not invented metrics.

## Mechanic incident lifecycle

Detect an anomaly via deterministic checks, capture bounded redacted diagnostics, map to an approved procedure, run only the permitted action with a cooldown, verify and escalate if it fails. For example, restarting a failed FTL service requires known scope and fallback access. Keep all maintenance separate from DNS request processing. No model-generated shell commands. Android diagnostics are limited by the app sandbox, permissions and OS lifecycle; no promise of full phone self-repair.

## Resource allocation

Sentinel (Pi 3B) remains DNS-only. Cortex (Pi 4B 4 GB) hosts the reference controller and local DB. Nexus (Samsung S10+) provides the interface and optional foreground inference. Athena (Pi 5 8 GB) is the separate model endpoint and analysis tier. These logical roles can run on alternative compatible devices. The lab runs all handlers on any one Python host. Route simple requests to deterministic handlers, bounded summaries to a small local model if benchmarked, and complex tasks to opt-in cloud inference only if privacy and budget permit. Use one queue initially, concurrency caps, timeouts, backpressure and no recursive delegation. Do not assume pooled CPU/RAM or distributed inference improves latency.

## Live integration handover

1. Run the completed offline lab and its unit tests. For live integration, implement and test a deterministic authenticated Pi-hole adapter; inspect installed v6 API schema at `/api/docs`.
2. Extend the lab approval model with authenticated identity, persistent policy state, audit and durable expiry. Test in an isolated lab before touching production.
3. Add read-only Mechanic health checks and Hunter proposal queue.
4. Add Commander UI, optional inference adapter and budget enforcement only if justified.

See [interface contract](interface-contract.md), [security](security.md), [validation](validation.md) and [roadmap](roadmap.md).
