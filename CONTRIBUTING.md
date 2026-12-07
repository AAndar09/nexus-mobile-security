# Contributing

Open an issue describing the problem, scope, proposed change and validation. Do not attach private network details. Use a short-lived branch and a descriptive commit, for example `docs: clarify DNS rollback`. Keep changes small; use a pull request with the supplied template. For major design changes, add an ADR with context, alternatives, consequences and status. Do not describe proposed features as deployed.

Before opening a PR run:

```sh
python3 scripts/check_repository.py
python3 -m unittest discover -s tests -v
```

The checks and offline agent regression tests use Python 3.10+ and do not deploy anything. Include validation notes and mark unexecuted hardware tests honestly. Prefer official upstream links, document versions and include rollback for operational changes. Follow the [security policy](SECURITY.md) for vulnerabilities. Be respectful, factual and constructive; no harassment or publication of others' private information.
