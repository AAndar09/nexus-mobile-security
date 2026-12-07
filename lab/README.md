# Offline agent lab

A standard-library-only, deterministic reference implementation of the four agent responsibilities. This is a simulation, not a real Pi-hole controller, LLM integration, Android app or production security boundary. It is deliberately small so the design can be demonstrated without additional expenditure.

From the repository root, on any Python 3.10+ platform:

```sh
python3 -m lab.nexus_lab
python3 -m lab.nexus_lab --interactive
python3 -m unittest discover -s tests -v
```

| Command | Expected simulated behaviour |
| --- | --- |
| `block example.org` | Guardian proposes an exact-domain action; state remains unchanged |
| `approve` / `reject` | Apply or discard the pending simulated proposal |
| `check example.org` | Read the fake backend's allowed/blocked/unavailable status |
| `unblock example.org` | Propose removal; explicit approval still required |
| `scan ads.example.org` | Hunter identifies a synthetic catalogue match; no policy change |
| `scan unknown.example.org` | Hunter abstains without supporting evidence |
| `fault` / `repair` | Mechanic demonstrates one simulated restart; repeated failure escalates |
| `model off` | Commander marks optional inference unavailable; deterministic rules still work |
| `audit` | Show in-memory simulated action history |
| `quit` | Exit; simulated state is discarded |

All domain examples are synthetic. No commands contact an external host, resolve a domain, restart a service or modify a file. There is no separate authentication because the lab is a local, single-user CLI with no listener or privileged effects. An in-memory approval is not a production authorisation control. Permanent/temporary live rules, persistent expiry, authenticated APIs, actual model calls, real service repairs and distributed transport remain outside the lab. See [integration contract](../docs/interface-contract.md) for production requirements.
