#!/usr/bin/env python3
"""Scan a repository for private names, personal data, private paths, and secrets.

Two layers of checks run over every file Git would publish (tracked plus untracked,
not ignored), over file paths, and over commit metadata:

1. Built-in generic rules: email addresses, IPv4 literals, home-directory and
   mounted-volume paths, and common API key and token formats.
2. A private denylist: case-insensitive substrings, one per line, read from
   ``.sanitize-denylist.local.txt`` at the repository root (gitignored) and from any
   ``--denylist`` files. The list is never committed, because a public list of
   forbidden names would leak those names.

Exit codes: 0 when clean, 1 when any finding is reported, 2 on usage errors.

A line containing ``sanitize-ignore`` is skipped by the generic rules only; denylist
terms are always enforced.
"""

from __future__ import annotations

import argparse
import ipaddress
import re
import subprocess
import sys
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path

DEFAULT_DENYLIST_NAME = ".sanitize-denylist.local.txt"
IGNORE_MARKER = "sanitize-ignore"
MAX_FILE_BYTES = 5 * 1024 * 1024
BINARY_PROBE_BYTES = 8192


@dataclass(frozen=True)
class Rule:
    name: str
    pattern: re.Pattern[str]
    is_secret: bool = False


@dataclass(frozen=True)
class Finding:
    location: str
    rule: str
    excerpt: str


# Patterns are written so that their own source text matches neither them nor common
# literal key prefixes, which lets this script scan itself without an exemption.
SECRET_RULES: tuple[Rule, ...] = (
    Rule("openai-style-key", re.compile(r"\bs[k]-[A-Za-z0-9_\-]{16,}"), is_secret=True),
    Rule("google-api-key", re.compile(r"\bA[I]za[0-9A-Za-z_\-]{30,}"), is_secret=True),
    Rule("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"), is_secret=True),
    Rule("github-fine-grained-token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}"), is_secret=True),
    Rule("gitlab-token", re.compile(r"\bglpat-[A-Za-z0-9_\-]{20,}"), is_secret=True),
    Rule("aws-access-key", re.compile(r"\b(?:A[K]IA|A[S]IA)[0-9A-Z]{16}\b"), is_secret=True),
    Rule("slack-token", re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"), is_secret=True),
    Rule("private-key-block", re.compile(r"-{5}BEGIN[A-Z ]*PRIVATE KEY-{5}"), is_secret=True),
    Rule("bearer-token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{24,}"), is_secret=True),
    Rule(
        "assigned-secret",
        re.compile(r"(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d)\b\s*[:=]\s*['\"][^'\"\s<>$]{8,}['\"]"),
        is_secret=True,
    ),
)

PATH_RULES: tuple[Rule, ...] = (
    Rule("home-directory-path", re.compile(r"/(?:home|Users)/[A-Za-z0-9._\-]+")),
    Rule("mounted-volume-path", re.compile(r"/ssd\d*/")),
    Rule("windows-user-path", re.compile(r"(?i)\b[A-Z]:\\{1,2}Users\\{1,2}[A-Za-z0-9._\-]+")),
)

EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b")
ALLOWED_EMAIL_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"(?i)^no-?reply@"),
    re.compile(r"^git@"),  # SSH remote URLs; internal hostnames belong in the denylist
    re.compile(r"(?i)@example\.(?:com|org|net)$"),
    re.compile(r"(?i)@users\.noreply\.github\.com$"),
)

IPV4_PATTERN = re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])")
ALLOWED_IPV4_NETWORKS: tuple[ipaddress.IPv4Network, ...] = tuple(
    ipaddress.IPv4Network(net)
    for net in ("127.0.0.0/8", "0.0.0.0/32", "192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24")
)
CGNAT_NETWORK = ipaddress.IPv4Network("100.64.0.0/10")  # sanitize-ignore


def main() -> int:
    args = _parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        print(f"error: {root} is not a directory", file=sys.stderr)
        return 2

    denylist_paths = _denylist_paths(root=root, extra=args.denylist)
    missing = [path for path in args.denylist if not path.is_file()]
    if missing:
        print(f"error: denylist file not found: {', '.join(map(str, missing))}", file=sys.stderr)
        return 2
    terms = _load_terms(denylist_paths)
    if not terms and args.require_denylist:
        print(f"error: no denylist terms loaded; create {DEFAULT_DENYLIST_NAME}", file=sys.stderr)
        return 2

    files = _files_to_scan(root=root, all_files=args.all_files, exclude={p.resolve() for p in denylist_paths})
    findings: list[Finding] = []
    scanned = 0
    for path in files:
        relative = path.relative_to(root).as_posix()
        findings.extend(_scan_text(f"{relative} (path)", relative, terms=terms, generic=False))
        text = _read_text(path)
        if text is None:
            continue
        scanned += 1
        for line_number, line in enumerate(text.splitlines(), start=1):
            findings.extend(_scan_text(f"{relative}:{line_number}", line, terms=terms, generic=True))

    commits = 0
    if not args.no_git_meta:
        for sha, metadata in _commit_metadata(root):
            commits += 1
            for line_number, line in enumerate(metadata.splitlines(), start=1):
                findings.extend(_scan_text(f"commit {sha[:12]} meta:{line_number}", line, terms=terms, generic=True))

    _report(findings=findings, scanned=scanned, commits=commits, term_count=len(terms))
    return 1 if findings else 0


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--denylist", type=Path, action="append", default=[], help="extra denylist file (repeatable)")
    parser.add_argument("--require-denylist", action="store_true", help="fail if no denylist terms are loaded")
    parser.add_argument("--all-files", action="store_true", help="scan every file, including gitignored ones")
    parser.add_argument("--no-git-meta", action="store_true", help="skip commit author, committer, and message checks")
    return parser.parse_args()


def _denylist_paths(*, root: Path, extra: Iterable[Path]) -> list[Path]:
    paths = [root / DEFAULT_DENYLIST_NAME] if (root / DEFAULT_DENYLIST_NAME).is_file() else []
    return paths + [path for path in extra if path.is_file()]


def _load_terms(paths: Iterable[Path]) -> tuple[str, ...]:
    terms: set[str] = set()
    for path in paths:
        for raw in path.read_text(encoding="utf-8").splitlines():
            term = raw.strip().lower()
            if term and not term.startswith("#"):
                terms.add(term)
    return tuple(sorted(terms))


def _files_to_scan(*, root: Path, all_files: bool, exclude: set[Path]) -> list[Path]:
    candidates = None if all_files else _git_publishable_files(root)
    if candidates is None:
        candidates = [path for path in root.rglob("*") if ".git" not in path.relative_to(root).parts]
    return sorted(path for path in candidates if path.is_file() and path.resolve() not in exclude)


def _git_publishable_files(root: Path) -> list[Path] | None:
    result = _git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    if result is None:
        return None
    return [root / name for name in result.split("\0") if name]


def _commit_metadata(root: Path) -> Iterator[tuple[str, str]]:
    output = _git(root, "log", "--all", "--format=%H%x00%an <%ae>%n%cn <%ce>%n%B%x1e")
    for record in (output or "").split("\x1e"):
        sha, _, metadata = record.strip().partition("\0")
        if sha:
            yield sha, metadata


def _git(root: Path, *args: str) -> str | None:
    try:
        completed = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=False)
    except FileNotFoundError:
        return None
    return completed.stdout if completed.returncode == 0 else None


def _read_text(path: Path) -> str | None:
    if path.stat().st_size > MAX_FILE_BYTES:
        print(f"warning: skipped large file {path}", file=sys.stderr)
        return None
    data = path.read_bytes()
    if b"\0" in data[:BINARY_PROBE_BYTES]:
        return None
    return data.decode("utf-8", errors="replace")


def _scan_text(location: str, text: str, *, terms: tuple[str, ...], generic: bool) -> list[Finding]:
    lowered = text.lower()
    findings = [Finding(location, "denylist", term) for term in terms if term in lowered]
    if not generic or IGNORE_MARKER in text:
        return findings
    for rule in SECRET_RULES + PATH_RULES:
        for match in rule.pattern.finditer(text):
            excerpt = _mask(match.group(0)) if rule.is_secret else match.group(0)
            findings.append(Finding(location, rule.name, excerpt))
    findings.extend(Finding(location, "email", email) for email in _disallowed_emails(text))
    findings.extend(Finding(location, label, ip) for label, ip in _disallowed_ipv4(text))
    return findings


def _disallowed_emails(text: str) -> Iterator[str]:
    for match in EMAIL_PATTERN.finditer(text):
        email = match.group(0)
        if not any(pattern.search(email) for pattern in ALLOWED_EMAIL_PATTERNS):
            yield email


def _disallowed_ipv4(text: str) -> Iterator[tuple[str, str]]:
    for match in IPV4_PATTERN.finditer(text):
        try:
            address = ipaddress.IPv4Address(match.group(0))
        except ipaddress.AddressValueError:
            continue
        if any(address in network for network in ALLOWED_IPV4_NETWORKS):
            continue
        if address in CGNAT_NETWORK:
            yield "ipv4-cgnat-or-tailscale", match.group(0)
        elif address.is_private:
            yield "ipv4-private", match.group(0)
        else:
            yield "ipv4-public", match.group(0)


def _mask(secret: str) -> str:
    return secret if len(secret) <= 8 else f"{secret[:4]}...{secret[-2:]}"


def _report(*, findings: list[Finding], scanned: int, commits: int, term_count: int) -> None:
    for finding in findings:
        print(f"{finding.location}: [{finding.rule}] {finding.excerpt}")
    if term_count == 0:
        print(
            f"warning: no denylist terms loaded; only generic rules ran (add {DEFAULT_DENYLIST_NAME})",
            file=sys.stderr,
        )
    status = "FAIL" if findings else "OK"
    print(
        f"{status}: {len(findings)} hits · {scanned} files · {commits} commits · "
        f"{term_count} denylist terms · {len(SECRET_RULES) + len(PATH_RULES) + 2} generic rules"
    )


if __name__ == "__main__":
    sys.exit(main())
