# Release gates and validation backlog

The reference architecture is complete. Deployment can stop at the minimum DNS topology or extend to the four-node reference configuration. The table distinguishes completed repository deliverables from live acceptance gates.

| Deliverable | Gate | Status |
| --- | --- | --- |
| Baseline DNS design and runbook | Reproducible setup, backup and rollback | Documented; Pi-hole owner-reported operational |
| Four-node reference architecture | Hardware mapping, interfaces, failure isolation and ADRs | Complete design |
| Agent demonstration | Offline CLI, scenario and regression tests L01-L07 | Implemented in this repository |
| Independent reproduction | B01-B09 or justified skips | Not run on reference hardware |
| Optional network extensions | E01/E02 | Not run |
| Optional model host | M01-M03: health, completion, private tunnel, capacity measurement | Documented recipe; not run |
| Live agent integration | A01-A07, real auth, audit, persistent expiry, version-specific API | Separate implementation; not run |

The last four gates are not implied delivery commitments. Revisit them when the operational benefit warrants the work. Use issues and pull requests for changes, ADRs for major decisions and redacted evidence for real results. Do not invent historical milestones or imply a passed hardware test from a successful lab regression.
