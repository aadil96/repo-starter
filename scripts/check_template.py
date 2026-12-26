#!/usr/bin/env python3
"""Baseline lint, typecheck, and test checks for the repo-starter template.

Uses only the Python standard library. Replace the CI commands with the
project's own stack checks when the template is adopted.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = (
    "AGENTS.md",
    "CLAUDE.md",
    "DECISIONS.md",
    "POLICIES.md",
    "TROUBLESHOOTING.md",
    "README.md",
    ".github/workflows/ci.yml",
    "scripts/check_template.py",
    "src/.gitkeep",
    "tests/.gitkeep",
)

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SECRET_RE = re.compile(r"secrets\.|ghp_|github_pat_|FACTORY_GH_TOKEN|TEIGMA_GH_TOKEN")


def fail(errors: list[str]) -> int:
    for error in errors:
        print(error, file=sys.stderr)
    return 1


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def lint() -> list[str]:
    errors: list[str] = []
    for rel in REQUIRED_FILES:
        path = ROOT / rel
        if not path.is_file():
            errors.append(f"missing required file: {rel}")
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix not in {".md", ".yml", ".yaml", ".py"} and path.name != ".gitkeep":
            continue
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT).as_posix()
        if text and not text.endswith("\n"):
            errors.append(f"{rel}: missing trailing newline")
        for i, line in enumerate(text.splitlines(), 1):
            if line.rstrip(" \t") != line:
                errors.append(f"{rel}:{i}: trailing whitespace")
    ci = ROOT / ".github/workflows/ci.yml"
    if ci.is_file():
        text = ci.read_text(encoding="utf-8")
        if SECRET_RE.search(text):
            errors.append(".github/workflows/ci.yml: must not reference secrets or tokens")
        for needle in ("pull_request", "push", "lint", "typecheck", "test"):
            if needle not in text:
                errors.append(f".github/workflows/ci.yml: missing {needle}")
    return errors


def require_fields(rel: str, fields: tuple[str, ...], errors: list[str]) -> None:
    path = ROOT / rel
    if not path.is_file():
        errors.append(f"missing required file: {rel}")
        return
    text = path.read_text(encoding="utf-8")
    for field in fields:
        if field not in text:
            errors.append(f"{rel}: missing {field}")


def typecheck() -> list[str]:
    errors: list[str] = []
    require_fields(
        "AGENTS.md",
        (
            "## Commands",
            "Install:",
            "Develop:",
            "Test:",
            "Lint:",
            "Build:",
            "## Invariants",
            "DECISIONS.md",
            "POLICIES.md",
            "TROUBLESHOOTING.md",
        ),
        errors,
    )
    require_fields("CLAUDE.md", ("AGENTS.md",), errors)
    require_fields(
        "DECISIONS.md",
        ("## D-001:", "Status:", "Decision:", "Reason:", "Source:", "Revisit when:", "Superseded"),
        errors,
    )
    require_fields(
        "POLICIES.md",
        ("## P-001:", "Status:", "Requirement:", "Applies to:", "Enforcement:"),
        errors,
    )
    require_fields(
        "TROUBLESHOOTING.md",
        (
            "Date:",
            "Symptom:",
            "Cause:",
            "Resolution:",
            "Applies when:",
            "Stops applying when:",
            "Evidence:",
        ),
        errors,
    )
    claude = ROOT / "CLAUDE.md"
    if claude.is_file():
        body = claude.read_text(encoding="utf-8")
        if "## Commands" in body or "## Invariants" in body:
            errors.append("CLAUDE.md: point to AGENTS.md; do not copy its instructions")
    return errors


def relative_links(rel: str) -> list[str]:
    errors: list[str] = []
    path = ROOT / rel
    if not path.is_file():
        return [f"missing required file: {rel}"]
    base = path.parent
    for target in LINK_RE.findall(path.read_text(encoding="utf-8")):
        target = target.strip()
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        resolved = (base / target).resolve()
        try:
            resolved.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f"{rel}: link escapes the repository: {target}")
            continue
        if not resolved.exists():
            errors.append(f"{rel}: broken relative link: {target}")
    return errors


def test() -> list[str]:
    errors: list[str] = []
    for rel in ("AGENTS.md", "CLAUDE.md", "README.md"):
        errors.extend(relative_links(rel))
    agents = ROOT / "AGENTS.md"
    if agents.is_file():
        text = agents.read_text(encoding="utf-8")
        for name in ("DECISIONS.md", "POLICIES.md", "TROUBLESHOOTING.md"):
            if f"]({name})" not in text:
                errors.append(f"AGENTS.md: missing link to {name}")
    claude = ROOT / "CLAUDE.md"
    if claude.is_file() and "](AGENTS.md)" not in claude.read_text(encoding="utf-8"):
        errors.append("CLAUDE.md: missing link to AGENTS.md")
    return errors


COMMANDS = {"lint": lint, "typecheck": typecheck, "test": test}


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] not in COMMANDS:
        print("usage: python3 scripts/check_template.py {lint|typecheck|test}", file=sys.stderr)
        return 2
    errors = COMMANDS[argv[1]]()
    if errors:
        return fail(errors)
    print(f"{argv[1]}: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
