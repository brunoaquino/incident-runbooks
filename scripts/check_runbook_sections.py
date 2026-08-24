#!/usr/bin/env python3
"""Fail when a runbook is missing a required section heading or an empty body.

Required headings:

* Severity   — also "Severity classification"
* Comms      — also "Communications" / "Communication"
* Rollback   — also "Rollback / mitigation" / "Mitigation and rollback"

Usage:
    python3 scripts/check_runbook_sections.py runbooks
    python3 scripts/check_runbook_sections.py --self-test
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED = ("Severity", "Comms", "Rollback")
SKIP_NAMES = frozenset({"template.md", "README.md"})

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)

SECTION_PATTERNS: dict[str, re.Pattern[str]] = {
    "Severity": re.compile(r"^Severity(\s+classification)?$", re.IGNORECASE),
    "Comms": re.compile(r"^Comms$|^Communications?$", re.IGNORECASE),
    "Rollback": re.compile(
        r"^(Rollback(\s*/\s*mitigation)?|Mitigation and rollback)$",
        re.IGNORECASE,
    ),
}


def parse_sections(text: str) -> list[tuple[str, str]]:
    """Return (heading, body) pairs in document order."""
    matches = list(HEADING_RE.finditer(text))
    sections: list[tuple[str, str]] = []
    for index, match in enumerate(matches):
        title = match.group(2).strip()
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        sections.append((title, body))
    return sections


def classify(heading: str) -> str | None:
    for name, pattern in SECTION_PATTERNS.items():
        if pattern.match(heading.strip()):
            return name
    return None


def findings(text: str) -> list[str]:
    problems: list[str] = []
    seen: dict[str, str] = {}
    for heading, body in parse_sections(text):
        name = classify(heading)
        if name is None:
            continue
        seen[name] = body

    for name in REQUIRED:
        if name not in seen:
            problems.append(f"missing heading: {name}")
            continue
        if not seen[name]:
            problems.append(f"empty section: {name}")
    return problems


def iter_runbook_files(root: Path) -> list[Path]:
    if not root.is_dir():
        raise FileNotFoundError(f"not a directory: {root}")
    return [
        path
        for path in sorted(root.glob("*.md"))
        if path.name not in SKIP_NAMES
    ]


def check_tree(root: Path) -> list[str]:
    files = iter_runbook_files(root)
    if not files:
        return [f"no runbook markdown files in {root}"]
    errors: list[str] = []
    for path in files:
        for problem in findings(path.read_text(encoding="utf-8")):
            errors.append(f"{path}: {problem}")
    return errors


def self_test() -> int:
    here = Path(__file__).resolve().parent.parent
    fixtures = here / "tests" / "fixtures"
    cases = (
        ("valid-runbook.md", []),
        ("missing-severity.md", ["missing heading: Severity"]),
        ("missing-comms.md", ["missing heading: Comms"]),
        ("missing-rollback.md", ["missing heading: Rollback"]),
        ("empty-rollback.md", ["empty section: Rollback"]),
    )
    failed = 0
    for name, expected in cases:
        path = fixtures / name
        got = findings(path.read_text(encoding="utf-8"))
        if got != expected:
            failed += 1
            print(f"SELF-TEST FAIL {name}", file=sys.stderr)
            print(f"  expected: {expected}", file=sys.stderr)
            print(f"  got:      {got}", file=sys.stderr)
    if failed:
        print(f"{failed} self-test(s) failed", file=sys.stderr)
        return 1
    print(f"ok: {len(cases)} self-tests")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "root",
        nargs="?",
        type=Path,
        help="directory of runbook files (default: runbooks next to this repo)",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="run fixture checks and exit",
    )
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()

    root = args.root
    if root is None:
        root = Path(__file__).resolve().parent.parent / "runbooks"

    try:
        errors = check_tree(root)
    except FileNotFoundError as exc:
        print(exc, file=sys.stderr)
        return 2

    if errors:
        print("Runbook lint failed:", file=sys.stderr)
        for error in errors:
            print(f"  {error}", file=sys.stderr)
        return 1

    files = iter_runbook_files(root)
    print(f"ok: {len(files)} runbook(s) have Severity, Comms, Rollback")
    return 0


if __name__ == "__main__":
    sys.exit(main())
