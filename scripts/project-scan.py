#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path


def run_command(args: list[str], cwd: Path) -> str:
    try:
        result = subprocess.run(
            args,
            cwd=str(cwd),
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""
    return result.stdout.strip()


def repo_root(cwd: Path) -> Path:
    root = run_command(["git", "rev-parse", "--show-toplevel"], cwd)
    return Path(root) if root else cwd


def changed_files(root: Path) -> list[str]:
    output = run_command(["git", "status", "--porcelain", "--untracked-files=all"], root)
    files: list[str] = []
    for line in output.splitlines():
        match = re.match(r"^.. (.+)$", line)
        if not match:
            continue
        path = match.group(1)
        if " -> " in path:
            path = path.split(" -> ", 1)[1]
        files.append(path.strip())
    return files


def repo_files(root: Path) -> list[str]:
    ignored_dirs = {".git", "node_modules", "dist", "build"}
    items: list[str] = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in ignored_dirs for part in path.parts):
            continue
        items.append(str(path.relative_to(root)))
    return items


def detect_language(path: str) -> str | None:
    lower = path.lower()
    name = Path(lower).name
    suffix = Path(lower).suffix
    if name == "dockerfile":
        return "Dockerfile"
    if name == "makefile":
        return "Make"
    if name == "justfile":
        return "Just"
    if name == "cmakelists.txt":
        return "CMake"
    mapping = {
        ".py": "Python",
        ".js": "JavaScript",
        ".mjs": "JavaScript",
        ".cjs": "JavaScript",
        ".ts": "TypeScript",
        ".tsx": "TypeScript",
        ".jsx": "JavaScript",
        ".go": "Go",
        ".rs": "Rust",
        ".java": "Java",
        ".kt": "Kotlin",
        ".c": "C",
        ".h": "C",
        ".cc": "C++",
        ".cpp": "C++",
        ".cxx": "C++",
        ".hpp": "C++",
        ".cs": "C#",
        ".rb": "Ruby",
        ".php": "PHP",
        ".swift": "Swift",
        ".scala": "Scala",
        ".sh": "Shell",
        ".bash": "Shell",
        ".lua": "Lua",
        ".sql": "SQL",
        ".md": "Markdown",
        ".yaml": "YAML",
        ".yml": "YAML",
        ".toml": "TOML",
        ".json": "JSON",
    }
    return mapping.get(suffix)


def existing_files(root: Path, candidates: list[str]) -> list[str]:
    return [candidate for candidate in candidates if (root / candidate).is_file()]


def parse_args(argv: list[str]) -> str:
    if len(argv) > 1 and argv[1] in {"help", "--help", "-h"}:
        print(
            "YOSkills Project Scan\n\n"
            "Usage:\n"
            "  ./scripts/project-scan.sh [--format json|markdown]\n"
            "  ./scripts/project-scan.sh help\n"
        )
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
    root = repo_root(cwd)
    branch = run_command(["git", "branch", "--show-current"], root) or "detached-or-no-git"
    is_git_repo = bool(run_command(["git", "rev-parse", "--show-toplevel"], root))
    changed = changed_files(root) if is_git_repo else []
    files = repo_files(root)
    language_counts = Counter(filter(None, (detect_language(path) for path in files)))
    languages = [name for name, _count in language_counts.most_common(8)]
    payload = {
        "repo_root": str(root),
        "project_name": root.name,
        "branch": branch,
        "is_git_repo": is_git_repo,
        "changed_files_count": len(changed),
        "changed_files": changed,
        "languages": languages,
        "build_files": existing_files(root, ["package.json", "pyproject.toml", "setup.py", "Makefile", "justfile", "go.mod", "Cargo.toml", "Gemfile", "composer.json", "pom.xml", "build.gradle", "CMakeLists.txt"]),
        "test_files": existing_files(root, ["pytest.ini", "tox.ini", "nosetests.ini", "conftest.py", "jest.config.js", "jest.config.ts", "vitest.config.ts", "vitest.config.js", "playwright.config.ts", "playwright.config.js", "cypress.config.ts", "cypress.config.js", "phpunit.xml", "go.mod", "Cargo.toml"]),
        "quality_files": existing_files(root, [".editorconfig", ".prettierrc", ".prettierrc.json", ".prettierrc.yml", ".eslintrc", ".eslintrc.js", ".eslintrc.cjs", ".eslintrc.json", ".flake8", ".ruff.toml", "ruff.toml", "mypy.ini", "pyrightconfig.json", "tsconfig.json", "biome.json", "shellcheckrc", ".golangci.yml", ".golangci.yaml"]),
    }
    if fmt == "json":
        print(json.dumps(payload, indent=2))
        return 0
    print("# Project Scan\n")
    print(f"- Repo root: `{payload['repo_root']}`")
    print(f"- Project: `{payload['project_name']}`")
    print(f"- Branch: `{payload['branch']}`")
    print(f"- Changed files: `{payload['changed_files_count']}`")
    for section, key in [("Languages", "languages"), ("Build Files", "build_files"), ("Test Files", "test_files"), ("Quality Files", "quality_files"), ("Changed Files", "changed_files")]:
        print(f"\n## {section}")
        values = payload[key]
        if values:
            for value in values:
                print(f"- `{value}`")
        else:
            print("- None detected")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
