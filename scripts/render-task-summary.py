#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from task_tracker_lib import TaskTracker, error


HELP_TEXT = """YOSkills Task Summary Renderer

Usage:
  ./scripts/render-task-summary.sh [skill] [--format markdown|json]
  ./scripts/render-task-summary.sh help

Output:
  Renders a compact summary of the current active task so a new conversation
  can recover context without reading the full task document.
"""


def build_tracker() -> TaskTracker:
    script_dir = Path(__file__).resolve().parent
    return TaskTracker(
        project_dir=script_dir.parent,
        home=Path(os.environ.get("HOME", str(Path.home()))),
        work_dir=Path.cwd(),
    )


def main(argv: list[str]) -> int:
    if len(argv) > 1 and argv[1] in {"help", "--help", "-h"}:
        print(HELP_TEXT)
        return 0

    skill_name = None
    fmt = "markdown"
    index = 1
    while index < len(argv):
        arg = argv[index]
        if arg == "--format":
            index += 1
            fmt = argv[index] if index < len(argv) else "markdown"
        elif skill_name is None:
            skill_name = arg
        else:
            error(f"Unexpected argument: {arg}")
        index += 1

    if fmt not in {"markdown", "json"}:
        error(f"Unsupported format: {fmt}")

    tracker = build_tracker()
    task_id, task, task_file = tracker.get_task_record(skill_name)
    recent_updates = tracker.recent_updates(task_file)

    payload = {
        "repo_root": str(tracker.repo_root),
        "task_id": task_id,
        "task_file": str(task_file),
        "skill": task["skill"],
        "title": task["title"],
        "status": task["status"],
        "resolution": task["resolution"],
        "current_phase": task["current_phase"],
        "next_action": task["next_action"],
        "resume_prompt": task["resume_prompt"],
        "updated_at": task["updated_at"],
        "recent_updates": recent_updates,
    }

    if fmt == "json":
        print(json.dumps(payload, indent=2))
        return 0

    print("# Task Summary")
    print()
    print(f"- Task ID: `{payload['task_id']}`")
    print(f"- Skill: `{payload['skill']}`")
    print(f"- Title: `{payload['title']}`")
    print(f"- Status: `{payload['status']}`")
    print(f"- Current phase: `{payload['current_phase']}`")
    print(f"- Next action: `{payload['next_action']}`")
    print(f"- Resume prompt: `{payload['resume_prompt']}`")
    print(f"- Updated: `{payload['updated_at']}`")
    print(f"- Task file: `{payload['task_file']}`")
    print()
    print("## Recent Updates")
    if recent_updates:
        for entry in recent_updates:
            print(f"- [{entry['timestamp']}] {entry['text']}")
    else:
        print("- No change-log entries yet")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
