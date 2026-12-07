"""Offline, dependency-free checks for the documentation-first repository."""

import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md", "LICENSE", "SECURITY.md", "CONTRIBUTING.md", "CHANGELOG.md",
    "docs/architecture.md", "docs/requirements.md", "docs/deployment.md",
    "docs/operations.md", "docs/security.md", "docs/validation.md",
    "docs/agents.md", "docs/interface-contract.md", "docs/costs.md",
    "docs/extensions.md", "docs/roadmap.md", "docs/references.md",
    "docs/adr/README.md", "docs/evidence/README.md",
    "docs/retrospective.md", "docs/reference-deployment.md",
    "lab/README.md", "lab/nexus_lab.py", "tests/test_lab.py",
    "examples/inventory.example.json", "examples/proposal.example.json",
    ".github/workflows/repository-checks.yml",
)
LINK = re.compile(r"!?\[[^\]\n]*\]\(([^\s()]+)\)")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")


def local_links(text):
    """Yield simple inline Markdown links, excluding fenced code and external URLs."""
    fence = None
    for line in text.splitlines():
        marker = FENCE.match(line)
        if marker:
            char = marker.group(1)[0]
            if fence is None:
                fence = char
            elif fence == char:
                fence = None
            continue
        if fence:
            continue
        for match in LINK.finditer(line):
            target = urlsplit(match.group(1))
            if not target.scheme and not target.netloc and target.path:
                yield unquote(target.path)


def check(root):
    """Return a list of findings; never write to the repository."""
    root = root.resolve()
    errors = []
    for name in REQUIRED:
        if not (root / name).is_file():
            errors.append(f"Missing required file: {name}")
    paths = sorted(root.rglob("*.md"))
    paths.extend(sorted((root / "examples").glob("*.json")))
    for path in paths:
        if any(part in {".git", "private", "backups", "evidence-local"}
               for part in path.relative_to(root).parts):
            continue
        name = path.relative_to(root)
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{name}: cannot read: {exc}")
            continue
        if not text.endswith("\n"):
            errors.append(f"{name}: missing final newline")
        for number, line in enumerate(text.splitlines(), 1):
            if line != line.rstrip():
                errors.append(f"{name}:{number}: trailing whitespace")
        if path.suffix == ".json":
            try:
                json.loads(text)
            except json.JSONDecodeError as exc:
                errors.append(f"{name}: invalid JSON: {exc}")
            continue
        for target in local_links(text):
            resolved = (path.parent / target).resolve()
            if not resolved.is_relative_to(root) or not resolved.exists():
                errors.append(f"{name}: broken or out-of-tree link: {target}")
    return errors


def main():
    errors = check(ROOT)
    if errors:
        print("\n".join(errors))
        return 1
    print("PASS: required files, example JSON, local Markdown links and file hygiene")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
