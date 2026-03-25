#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path


RISK_PATTERNS = {
    "auth": re.compile(r"(^|/)(auth|oauth|login|session|permission|rbac|acl)(/|$)", re.IGNORECASE),
    "security": re.compile(r"(^|/)(security|crypto|secret|token|jwt)(/|$)", re.IGNORECASE),
    "payments": re.compile(r"(^|/)(payment|billing|invoice|checkout)(/|$)", re.IGNORECASE),
    "database": re.compile(r"(^|/)(db|database|migration|migrations|schema|sql)(/|$)", re.IGNORECASE),
    "config": re.compile(r"(^|/)(config|configs|settings|env)(/|$)", re.IGNORECASE),
    "infra": re.compile(r"(^|/)(infra|terraform|helm|k8s|deploy|deployment)(/|$)", re.IGNORECASE),
}

TODO_PATTERN = re.compile(r"(TODO|FIXME|XXX|HACK)")
TEST_PATTERN = re.compile(r"(^|/)(test|tests|__tests__|spec|specs|cypress|playwright)(/|$)|(^|/).*(test|spec)\.(js|jsx|ts|tsx|py|go|rb|php|java|kt|rs)$", re.IGNORECASE)
CONFIG_PATTERN = re.compile(r"(^|/)(package\.json|package-lock\.json|pnpm-lock\.yaml|yarn\.lock|pyproject\.toml|poetry\.lock|requirements.*\.txt|Cargo\.toml|go\.mod|go\.sum|Gemfile|Gemfile\.lock|pom\.xml|build\.gradle|Makefile|justfile|Dockerfile|docker-compose.*|\.github/|\.gitlab-ci\.yml|tsconfig\.json|eslint|prettier|mypy|ruff|pytest|tox|biome)", re.IGNORECASE)


def run_command(args: list[str], cwd: Path) -> str:
    try:
        result = subprocess.run(args, cwd=str(cwd), check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""
    return result.stdout.strip()


def parse_args(argv: list[str]) -> str:
    if len(argv) > 1 and argv[1] in {"help", "--help", "-h"}:
        print("YOSkills Review Prep\n\nUsage:\n  ./scripts/review-prep.sh [--format json|markdown]\n")
        raise SystemExit(0)
    fmt = "json"
    index = 1
    while index < len(argv):
        if argv[index] == "--format":
            index += 1
            fmt = argv[index] if index < len(argv) else "json"
        else:
            print(f"Error: Unknown option: {argv[index]}", file=sys.stderr)
            raise SystemExit(1)
        index += 1
    if fmt not in {"json", "markdown"}:
        print(f"Error: Unsupported format: {fmt}", file=sys.stderr)
        raise SystemExit(1)
    return fmt


def main(argv: list[str]) -> int:
    fmt = parse_args(argv)
    cwd = Path.cwd()
    root_output = run_command(["git", "rev-parse", "--show-toplevel"], cwd)
    repo_root = Path(root_output) if root_output else cwd
    changed_output = run_command(["git", "status", "--porcelain", "--untracked-files=all"], repo_root)
    changed_files = []
    for line in changed_output.splitlines():
        match = re.match(r"^.. (.+)$", line)
        if not match:
            continue
        path = match.group(1)
        if " -> " in path:
            path = path.split(" -> ", 1)[1]
        changed_files.append(path.strip())
    tests_touched = any(TEST_PATTERN.search(path) for path in changed_files)
    config_touched = any(CONFIG_PATTERN.search(path) for path in changed_files)
    risk_patterns = [name for name, pattern in RISK_PATTERNS.items() if any(pattern.search(path) for path in changed_files)]
    todo_markers = []
    for path_str in changed_files:
        path = repo_root / path_str
        if not path.is_file():
            continue
        try:
            lines = path.read_text(errors="ignore").splitlines()
        except OSError:
            continue
        for line_no, line in enumerate(lines, start=1):
            if TODO_PATTERN.search(line):
                todo_markers.append({"file": path_str, "line": line_no, "text": line.strip()})
    payload = {
        "repo_root": str(repo_root),
        "changed_files_count": len(changed_files),
        "changed_files": changed_files,
        "tests_touched": tests_touched,
        "config_touched": config_touched,
        "risk_patterns": risk_patterns,
        "todo_markers": todo_markers,
    }
    if fmt == "json":
        print(json.dumps(payload, indent=2))
        return 0
    print("# Review Prep\n")
    print(f"- Repo root: `{payload['repo_root']}`")
    print(f"- Changed files: `{payload['changed_files_count']}`")
    print(f"- Tests touched: `{str(payload['tests_touched']).lower()}`")
    print(f"- Config touched: `{str(payload['config_touched']).lower()}`")
    print("\n## Risk Patterns")
    if payload["risk_patterns"]:
        for item in payload["risk_patterns"]:
            print(f"- `{item}`")
    else:
        print("- None detected")
    print("\n## TODO/FIXME Markers")
    if payload["todo_markers"]:
        for item in payload["todo_markers"]:
            print(f"- `{item['file']}:{item['line']}` {item['text']}")
    else:
        print("- None detected")
    print("\n## Changed Files")
    if payload["changed_files"]:
        for item in payload["changed_files"]:
            print(f"- `{item}`")
    else:
        print("- None detected")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
