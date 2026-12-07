# Publishing on GitHub

This package contains a repository working tree, not an existing remote or fabricated commit history. The suggested name is `nexus-mobile-security`; choose your own name and review the proposed MIT licence and attribution before publishing. All sample addresses and test data are synthetic. No credentials are needed to run local checks.

1. Review README, versions, assumptions, licence and personal evidence. Keep operational data private. Add the author's real name or attribution only where appropriate; do not misrepresent AI-assisted design as independently implemented code.
2. Extract the archive, enter the repository folder and run local checks as documented in README. Initialise Git and inspect tracked files before committing:

```sh
git init -b main
git add .
git status --short
git diff --cached --stat
git diff --cached
```

Review the staged diff for private data, then commit using your configured Git identity:

```sh
git commit -m "docs: publish Nexus reference architecture and offline agent lab"
```

3. In GitHub, create a new empty repository (private initially recommended). Do not initialise another README, licence or gitignore. Copy the repository URL and substitute it below. Authenticate via GitHub CLI, credential manager or SSH; never embed a token in the URL.

```sh
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

4. Inspect the Actions tab for Repository checks. Enable private vulnerability reporting before publishing publicly; configure a main-branch ruleset or protection where available, requiring successful checks and pull requests as appropriate for your workflow. Enable available secret scanning and Dependabot alerts. These settings are not provisioned by the archive. Never grant public workflow access to home devices or secrets.
5. Add a description and topics such as `pihole`, `raspberry-pi`, `network-security`, `distributed-systems`, `architecture`, `android`, `documentation`, `homelab`. Create a `v0.2.0` release only after reviewing the actual CI result and accurately labelling the reference design, simulation and live evidence status. Make public only after privacy review.

For improvements, use short-lived branches, issues, pull requests and ADRs. Do not fabricate historical commits, badges, performance metrics or deployment results.
