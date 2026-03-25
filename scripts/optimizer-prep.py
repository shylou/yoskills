#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path


TODO_PATTERN = re.compile(r"(TODO|FIXME|XXX|HACK)")
DEBUG_PATTERN = re.compile(r"(console\.log|debugger;|print\(|fmt\.Print|fmt\.Printf|log\.Print|System\.out\.println|puts )")
SKIP_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".pdf", ".lock", ".map"}


def run_command(args: list[str], cwd: Path) -> str:
    try:
        result = subprocess.run(args, cwd=str(cwd), check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""
    return result.stdout.strip()


def parse_args(argv: list[str]) -> str:
    if len(argv) > 1 and argv[1] in {"help", "--help", "-h"}:
        print("YOSkills Optimizer Prep\n\nUsage:\n  ./scripts/optimizer-prep.sh [--format json|markdown]\n")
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


def repository_files(root: Path) -> list[str]:
    ignored = {".git", "node_modules", "dist", "build"}
    items = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in ignored for part in path.parts):
            continue
        items.append(str(path.relative_to(root)))
    return items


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
    scope_source = "changed_files" if changed_files else "repository"
    scope_files = changed_files or repository_files(repo_root)

    scan_files: list[str] = []
    for path_str in scope_files:
        path = repo_root / path_str
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        if suffix in SKIP_SUFFIXES or path.name.endswith(".min.js") or path.name.endswith(".min.css"):
            continue
        scan_files.append(path_str)

    large_files = []
    todo_markers = []
    debug_patterns = []
    long_lines = []
    for path_str in scan_files:
        path = repo_root / path_str
        try:
            lines = path.read_text(errors="ignore").splitlines()
        except OSError:
            continue
        if len(lines) >= 250:
            large_files.append({"file": path_str, "lines": len(lines)})
        for line_no, line in enumerate(lines, start=1):
            stripped = line.strip()
            if TODO_PATTERN.search(line):
                todo_markers.append({"file": path_str, "line": line_no, "text": stripped})
            if DEBUG_PATTERN.search(line):
                debug_patterns.append({"file": path_str, "line": line_no, "text": stripped})
            if len(line) > 140:
                long_lines.append({"file": path_str, "line": line_no, "text": line[:160]})
    large_files.sort(key=lambda item: item["lines"], reverse=True)
    payload = {
        "repo_root": str(repo_root),
        "scope_source": scope_source,
        "scope_files_count": len(scan_files),
        "scope_files": scan_files,
        "large_files": large_files[:10],
        "todo_markers": todo_markers,
        "debug_patterns": debug_patterns,
        "long_lines": long_lines[:20],
    }
    if fmt == "json":
        print(json.dumps(payload, indent=2))
        return 0
    print("# Optimizer Prep\n")
    print(f"- Repo root: `{payload['repo_root']}`")
    print(f"- Scope source: `{payload['scope_source']}`")
    print(f"- Scope files: `{payload['scope_files_count']}`")
    for section, key in [("Large Files", "large_files"), ("TODO/FIXME Markers", "todo_markers"), ("Debug Patterns", "debug_patterns"), ("Long Lines", "long_lines")]:
        print(f"\n## {section}")
        items = payload[key]
        if not items:
            print("- None detected")
            continue
        if key == "large_files":
            for item in items:
                print(f"- `{item['file']}` ({item['lines']} lines)")
        else:
            for item in items:
                print(f"- `{item['file']}:{item['line']}` {item['text']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
