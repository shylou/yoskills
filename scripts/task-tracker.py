#!/usr/bin/env python3
from __future__ import annotations

import os
import sys
from pathlib import Path

from task_tracker_lib import TaskTracker, error


HELP_TEXT = """YOSkills Task Tracker

Usage:
  ./scripts/task-tracker.sh init <skill> [summary]
  ./scripts/task-tracker.sh resume <skill> [summary]
  ./scripts/task-tracker.sh current [skill]
  ./scripts/task-tracker.sh note <skill> [note] [--phase <phase>] [--next <next_action>] [--status <active|paused|blocked>]
  ./scripts/task-tracker.sh complete <skill> [note]
  ./scripts/task-tracker.sh pause <skill> [note]
  ./scripts/task-tracker.sh block <skill> [note]
  ./scripts/task-tracker.sh cancel <skill> [note]
  ./scripts/task-tracker.sh latest <skill>
  ./scripts/task-tracker.sh list [skill]
  ./scripts/task-tracker.sh path
  ./scripts/task-tracker.sh help

Supported skills:
  bug-fix-workflow
  code-optimizer
  feature-dev-workflow
"""


def tracker() -> TaskTracker:
    script_dir = Path(__file__).resolve().parent
    project_dir = script_dir.parent
    return TaskTracker(
        project_dir=project_dir,
        home=Path(os.environ.get("HOME", str(Path.home()))),
        work_dir=Path.cwd(),
    )


def main(argv: list[str]) -> int:
    tt = tracker()
    command = argv[1] if len(argv) > 1 else "help"

    if command in {"help", "--help", "-h"}:
        print(HELP_TEXT)
        return 0

    if command == "init":
        skill = argv[2] if len(argv) > 2 else ""
        summary = argv[3] if len(argv) > 3 else "New task"
        print(tt.create_task(skill, summary))
        return 0

    if command == "resume":
        skill = argv[2] if len(argv) > 2 else ""
        summary = argv[3] if len(argv) > 3 else "Resumed task"
        print(tt.resume_task(skill, summary))
        return 0

    if command == "current":
        skill = argv[2] if len(argv) > 2 else None
        print(tt.current_task(skill))
        return 0

    if command == "note":
        if len(argv) < 3:
            error("Skill name required")
        skill = argv[2]
        note = "Progress updated"
        phase = ""
        next_action = ""
        status = "active"
        index = 3
        if index < len(argv) and not argv[index].startswith("--"):
            note = argv[index]
            index += 1
        while index < len(argv):
            option = argv[index]
            index += 1
            if option == "--phase":
                phase = argv[index] if index < len(argv) else ""
            elif option == "--next":
                next_action = argv[index] if index < len(argv) else ""
            elif option == "--status":
                status = argv[index] if index < len(argv) else ""
            else:
                error(f"Unknown option for note: {option}")
            index += 1
        print(tt.note_task(skill, note, phase, next_action, status))
        return 0

    if command == "complete":
        skill = argv[2] if len(argv) > 2 else ""
        note = argv[3] if len(argv) > 3 else "Task completed"
        print(tt.complete_task(skill, note))
        return 0

    if command == "pause":
        skill = argv[2] if len(argv) > 2 else ""
        note = argv[3] if len(argv) > 3 else "Task paused"
        print(tt.pause_task(skill, note))
        return 0

    if command == "block":
        skill = argv[2] if len(argv) > 2 else ""
        note = argv[3] if len(argv) > 3 else "Task blocked"
        print(tt.block_task(skill, note))
        return 0

    if command == "cancel":
        skill = argv[2] if len(argv) > 2 else ""
        note = argv[3] if len(argv) > 3 else "Task cancelled"
        print(tt.cancel_task(skill, note))
        return 0

    if command == "latest":
        skill = argv[2] if len(argv) > 2 else ""
        print(tt.latest_task(skill))
        return 0

    if command == "list":
        skill = argv[2] if len(argv) > 2 else None
        output = tt.list_tasks(skill)
        if output:
            print(output)
        return 0

    if command == "path":
        print(tt.path())
        return 0

    error(f"Unknown command: {command}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
