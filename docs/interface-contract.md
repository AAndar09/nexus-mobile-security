# Agent integration contract

This is the completed application-level design contract, not a running API or Pi-hole's upstream schema. It is intentionally implementation-neutral. The offline lab exercises a subset through a CLI; no listener is exposed in this release.

## Operations

| Operation | Input | Preconditions / effect |
| --- | --- | --- |
| `GET /v1/health` | Authenticated request | Return bounded service state, no secrets |
| `POST /v1/proposals` | Typed intent | Validate domain, group, duration, actor; no side effect |
| `POST /v1/proposals/{id}/approve` | Idempotency key, approval | Revalidate permission, expiry and previous state; apply once |
| `GET /v1/proposals/{id}` | Proposal ID | Return state only to authorised actor |
| `POST /v1/proposals/{id}/revert` | Idempotency key | Restore owned prior state if safe; detect conflicts |

Authentication and authorisation must be enforced on the server, not inferred from the model or client-supplied actor. Use private HTTPS, input length/rate limits, explicit user authentication and short-lived sessions. Pi-hole credentials stay in a separate adapter. Consult the [installed version's API documentation](https://docs.pi-hole.net/api/) before building that adapter.

## Example proposal (synthetic)

See [example JSON](../examples/proposal.example.json). A real group ID must resolve to an authorised group; never default to all devices. Canonicalise and validate IDNA/FQDN input, reject URL paths, wildcards, regex and shell metacharacters for exact-domain operations. Allow an explicit positive duration within policy; reject ambiguous or out-of-range requests. A permanent exception requires separate approval.

## States and errors

`proposed -> approved -> applying -> verified -> expired/reverted` with terminal `rejected`, `failed`, or `conflict` outcomes. Do not represent a partially applied rule as verified. Use 400 for invalid input, 401/403 for authentication/authorisation, 409 for conflicts, 429 for limits and 503 for unavailable dependencies. Return a correlation ID and safe reason; never return credentials or raw diagnostic dumps.

## Audit and persistence

Store server-derived actor ID, operation, proposal ID, policy decision, timestamps, prior state reference, independent verification result and expiry. Redact sensitive data and apply local retention. Use a unique operation key to avoid duplicates, durable expiry reconciliation and compare-before-revert to avoid deleting unrelated rules. SQLite is the reference single-writer local store for live integration; no distributed database is needed initially.

This contract requires separate implementation, automated security testing and integration tests before deployment.
