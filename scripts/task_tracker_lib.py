from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


SKILL_ALIASES = {
    "bug-fix-workflow": "bfw",
    "code-optimizer": "co",
    "feature-dev-workflow": "fdw",
}

SKILL_TEMPLATES = {
    "bug-fix-workflow": "bug-fix-workflow.md",
    "code-optimizer": "code-optimizer.md",
    "feature-dev-workflow": "feature-dev-workflow.md",
}

SKILL_INITIAL_PHASES = {
    "bug-fix-workflow": "Phase 1: Issue Discovery and Reproduction",
    "code-optimizer": "Phase 1: Baseline Analysis",
    "feature-dev-workflow": "Phase 1: Requirements Understanding",
}

SKILL_INITIAL_ACTIONS = {
    "bug-fix-workflow": "Collect logs, confirm reproduction, and assess impact",
    "code-optimizer": "Identify optimization scope and choose priority areas",
    "feature-dev-workflow": "Clarify requirements, acceptance criteria, and scope boundaries",
}

OPEN_STATUSES = {"active", "paused", "blocked"}
TERMINAL_STATUSES = {"completed", "cancelled"}


def error(message: str) -> None:
    print(f"Error: {message}", file=sys.stderr)
    raise SystemExit(1)


def run_command(args: list[str], cwd: Path | None = None) -> str:
    try:
        result = subprocess.run(
            args,
            cwd=str(cwd) if cwd else None,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""
    return result.stdout.strip()


def sanitize_token(value: str) -> str:
    value = re.sub(r"[\s/]+", "-", value)
    return re.sub(r"[^A-Za-z0-9_.-]", "", value)


def now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def now_display() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M")


@dataclass
class TaskTracker:
    project_dir: Path
    home: Path
    work_dir: Path

    @property
    def templates_dir(self) -> Path:
        return self.project_dir / "templates" / "task-tracking"

    @property
    def repo_root(self) -> Path:
        root = run_command(["git", "rev-parse", "--show-toplevel"], self.work_dir)
        return Path(root) if root else self.work_dir

    @property
    def branch_name(self) -> str:
        branch = run_command(["git", "branch", "--show-current"], self.work_dir)
        return sanitize_token(branch) if branch else "main"

    @property
    def project_name(self) -> str:
        return sanitize_token(self.repo_root.name)

    @property
    def tasks_dir(self) -> Path:
        encoded_root = str(self.repo_root).replace("/", "-")
        return self.home / ".claude" / "projects" / encoded_root / "memory" / "tasks"

    @property
    def index_path(self) -> Path:
        return self.tasks_dir / "_index.json"

    def ensure_storage(self) -> None:
        self.tasks_dir.mkdir(parents=True, exist_ok=True)
        if not self.index_path.exists():
            self.save_index(
                {
                    "version": 2,
                    "active_task_id": "",
                    "active_task_ids_by_skill": {},
                    "tasks": {},
                }
            )

    def load_index(self) -> dict[str, Any]:
        self.ensure_storage()
        return json.loads(self.index_path.read_text())

    def save_index(self, data: dict[str, Any]) -> None:
        self.index_path.write_text(json.dumps(data, indent=2) + "\n")

    def require_supported_skill(self, skill_name: str) -> None:
        if skill_name not in SKILL_ALIASES:
            error(f"Unsupported skill: {skill_name}")

    def require_open_status(self, status: str) -> None:
        if status not in OPEN_STATUSES:
            error(f"Unsupported status: {status}")

    def get_active_task_id(self, skill_name: str) -> str:
        index = self.load_index()
        task_ids = index.get("active_task_ids_by_skill", {}).get(skill_name, [])
        return task_ids[0] if task_ids else ""

    def get_task_field(self, task_id: str, field: str) -> str:
        index = self.load_index()
        task = index.get("tasks", {}).get(task_id, {})
        value = task.get(field, "")
        return str(value) if value is not None else ""

    def get_task_file(self, task_id: str) -> Path:
        file_name = self.get_task_field(task_id, "file")
        if not file_name:
            error(f"Task file not found for {task_id}")
        return self.tasks_dir / file_name

    def next_task_id(self, skill_name: str) -> str:
        alias_name = SKILL_ALIASES[skill_name]
        date_token = datetime.now().strftime("%Y%m%d")
        prefix = f"{alias_name}_{date_token}_"
        index = self.load_index()
        next_num = 1
        for task_id in index.get("tasks", {}):
            if task_id.startswith(prefix):
                try:
                    next_num = max(next_num, int(task_id.rsplit("_", 1)[1]) + 1)
                except ValueError:
                    continue
        return f"{alias_name}_{date_token}_{next_num:03d}"

    def render_template(
        self,
        template_path: Path,
        output_path: Path,
        task_id: str,
        skill_name: str,
        summary: str,
        current_phase: str,
        next_action: str,
        updated_at: str,
    ) -> None:
        created_date = datetime.now().strftime("%Y-%m-%d")
        created_ts = now_display()
        text = template_path.read_text()
        replacements = {
            "{TASK_ID}": task_id,
            "{SKILL_NAME}": skill_name,
            "{PROJECT_NAME}": self.project_name,
            "{BRANCH}": self.branch_name,
            "{YYYY-MM-DD HH:MM}": created_ts,
            "{YYYY-MM-DD}": created_date,
            "{DATE}": created_date,
            "{CURRENT_PHASE}": current_phase,
            "{UPDATED_AT}": updated_at,
            "{NEXT_ACTION}": next_action,
            "{BUG_SUMMARY}": summary,
            "{OPTIMIZATION_GOAL}": summary,
            "{FEATURE_SUMMARY}": summary,
            "{ACCEPTANCE_CRITERION_1}": "Define acceptance criterion 1",
            "{ACCEPTANCE_CRITERION_2}": "Define acceptance criterion 2",
            "{FILES}": "TBD",
            "{PERFORMANCE | READABILITY | MAINTAINABILITY | SECURITY | LOGGING | CLEANUP | STANDARDS}": "TBD",
            "{EXIT_CRITERIA}": "Mark the task complete after verification and final review",
            "{NOTES}": "TBD",
        }
        for key, value in replacements.items():
            text = text.replace(key, value)
        output_path.write_text(text)

    def set_metadata_field(self, file_path: Path, field: str, value: str) -> None:
        text = file_path.read_text()
        pattern = re.compile(rf"(^- \*\*{re.escape(field)}\*\*: ).*$", re.MULTILINE)
        new_text, count = pattern.subn(lambda match: match.group(1) + value, text, count=1)
        if count != 1:
            error(f"metadata field not found: {field}")
        file_path.write_text(new_text)

    def append_change_log(self, file_path: Path, note: str) -> None:
        text = file_path.read_text()
        entry = f"\n### {now_display()}\n- {note}\n"
        notes_header = "\n## Notes\n"
        if notes_header in text:
            text = text.replace(notes_header, entry + notes_header, 1)
        else:
            text = text.rstrip() + entry + "\n"
        file_path.write_text(text)

    def update_task_state(
        self,
        task_id: str,
        status: str,
        resolution: str,
        phase: str,
        next_action: str,
        note: str,
    ) -> None:
        file_path = self.get_task_file(task_id)
        if not file_path.exists():
            error(f"Task file not found for {task_id}")

        updated_at = now_iso()
        resume_prompt = f"Continue from {phase}. Next: {next_action}."

        self.set_metadata_field(file_path, "Status", status)
        self.set_metadata_field(file_path, "Resolution", resolution)
        self.set_metadata_field(file_path, "Current Phase", phase)
        self.set_metadata_field(file_path, "Next Action", next_action)
        self.set_metadata_field(file_path, "Resume Prompt", resume_prompt)
        self.set_metadata_field(file_path, "Updated", updated_at)
        if note:
            self.append_change_log(file_path, note)

        index = self.load_index()
        task = index["tasks"][task_id]
        task["status"] = status
        task["resolution"] = resolution
        task["current_phase"] = phase
        task["next_action"] = next_action
        task["resume_prompt"] = resume_prompt
        task["updated_at"] = updated_at

        skill_name = task["skill"]
        if status in TERMINAL_STATUSES:
            if index.get("active_task_id") == task_id:
                index["active_task_id"] = ""
            index.get("active_task_ids_by_skill", {}).pop(skill_name, None)
        else:
            index["active_task_id"] = task_id
            index.setdefault("active_task_ids_by_skill", {})[skill_name] = [task_id]

        self.save_index(index)

    def print_task_summary(self, task_id: str) -> str:
        task = self.load_index()["tasks"].get(task_id)
        if not task:
            error(f"Task record not found for {task_id}")
        lines = [
            f"Task ID: {task_id}",
            f"Skill: {task['skill']}",
            f"Status: {task['status']}",
            f"Resolution: {task['resolution']}",
            f"Title: {task['title']}",
            f"Current Phase: {task['current_phase']}",
            f"Next Action: {task['next_action']}",
            f"Resume Prompt: {task['resume_prompt']}",
            f"Updated At: {task['updated_at']}",
            f"File: {self.get_task_file(task_id)}",
        ]
        return "\n".join(lines)

    def create_task(self, skill_name: str, summary: str) -> str:
        self.require_supported_skill(skill_name)
        self.ensure_storage()

        template_path = self.templates_dir / SKILL_TEMPLATES[skill_name]
        if not template_path.exists():
            error(f"Template not found: {template_path}")

        task_id = self.next_task_id(skill_name)
        file_name = f"{task_id}.md"
        output_path = self.tasks_dir / file_name
        updated_at = now_iso()
        current_phase = SKILL_INITIAL_PHASES[skill_name]
        next_action = SKILL_INITIAL_ACTIONS[skill_name]
        resume_prompt = f"Continue from {current_phase}. Next: {next_action}."

        self.render_template(template_path, output_path, task_id, skill_name, summary, current_phase, next_action, updated_at)
        self.set_metadata_field(output_path, "Resume Prompt", resume_prompt)
        self.set_metadata_field(output_path, "Resolution", "")

        index = self.load_index()
        index["tasks"][task_id] = {
            "skill": skill_name,
            "title": summary,
            "status": "active",
            "resolution": "",
            "current_phase": current_phase,
            "next_action": next_action,
            "resume_prompt": resume_prompt,
            "updated_at": updated_at,
            "project": self.project_name,
            "branch": self.branch_name,
            "file": file_name,
        }
        index["active_task_id"] = task_id
        index.setdefault("active_task_ids_by_skill", {})[skill_name] = [task_id]
        self.save_index(index)
        return self.print_task_summary(task_id)

    def resume_task(self, skill_name: str, summary: str) -> str:
        self.require_supported_skill(skill_name)
        task_id = self.get_active_task_id(skill_name)
        if task_id:
            return self.print_task_summary(task_id)
        return self.create_task(skill_name, summary)

    def note_task(self, skill_name: str, note: str, phase: str, next_action: str, status: str) -> str:
        self.require_supported_skill(skill_name)
        self.require_open_status(status)
        task_id = self.get_active_task_id(skill_name)
        if not task_id:
            error(f"No active task found for {skill_name}")
        if not phase:
            phase = self.get_task_field(task_id, "current_phase")
        if not next_action:
            next_action = self.get_task_field(task_id, "next_action")
        self.update_task_state(task_id, status, "", phase, next_action, f"🔄 {note}")
        return self.print_task_summary(task_id)

    def complete_task(self, skill_name: str, note: str) -> str:
        task_id = self.get_active_task_id(skill_name)
        if not task_id:
            error(f"No active task found for {skill_name}")
        phase = self.get_task_field(task_id, "current_phase")
        self.update_task_state(task_id, "completed", "done", phase, "No further action required", f"✅ {note}")
        return self.print_task_summary(task_id)

    def pause_task(self, skill_name: str, note: str) -> str:
        task_id = self.get_active_task_id(skill_name)
        if not task_id:
            error(f"No active task found for {skill_name}")
        phase = self.get_task_field(task_id, "current_phase")
        next_action = self.get_task_field(task_id, "next_action")
        self.update_task_state(task_id, "paused", "", phase, next_action, f"⏸️ {note}")
        return self.print_task_summary(task_id)

    def block_task(self, skill_name: str, note: str) -> str:
        task_id = self.get_active_task_id(skill_name)
        if not task_id:
            error(f"No active task found for {skill_name}")
        phase = self.get_task_field(task_id, "current_phase")
        next_action = self.get_task_field(task_id, "next_action")
        self.update_task_state(task_id, "blocked", "blocked_external", phase, next_action, f"⛔ {note}")
        return self.print_task_summary(task_id)

    def cancel_task(self, skill_name: str, note: str) -> str:
        task_id = self.get_active_task_id(skill_name)
        if not task_id:
            error(f"No active task found for {skill_name}")
        phase = self.get_task_field(task_id, "current_phase")
        self.update_task_state(task_id, "cancelled", "wont_do", phase, "No further action required", f"🛑 {note}")
        return self.print_task_summary(task_id)

    def latest_task(self, skill_name: str) -> str:
        self.require_supported_skill(skill_name)
        index = self.load_index()
        matches = [
            (task_id, task)
            for task_id, task in index.get("tasks", {}).items()
            if task.get("skill") == skill_name
        ]
        if not matches:
            raise SystemExit(1)
        task_id, _task = sorted(matches, key=lambda item: item[1].get("updated_at", ""))[-1]
        return self.print_task_summary(task_id)

    def current_task(self, skill_name: str | None) -> str:
        index = self.load_index()
        if skill_name:
            self.require_supported_skill(skill_name)
            task_id = self.get_active_task_id(skill_name)
        else:
            task_id = index.get("active_task_id", "")
        if not task_id:
            raise SystemExit(1)
        return self.print_task_summary(task_id)

    def list_tasks(self, skill_name: str | None) -> str:
        index = self.load_index()
        entries = list(index.get("tasks", {}).items())
        if skill_name:
            self.require_supported_skill(skill_name)
            entries = [(task_id, task) for task_id, task in entries if task.get("skill") == skill_name]
        entries.sort(key=lambda item: item[1].get("updated_at", ""), reverse=True)
        return "\n".join(
            f"{task_id}\t{task.get('skill','')}\t{task.get('status','')}\t{task.get('current_phase','')}\t{task.get('updated_at','')}\t{task.get('title','')}"
            for task_id, task in entries
        )

    def path(self) -> str:
        self.ensure_storage()
        return str(self.tasks_dir)

    def get_task_record(self, skill_name: str | None) -> tuple[str, dict[str, Any], Path]:
        index = self.load_index()
        if skill_name:
            self.require_supported_skill(skill_name)
            task_id = self.get_active_task_id(skill_name)
        else:
            task_id = index.get("active_task_id", "")
        if not task_id:
            error("No active task found")
        task = index.get("tasks", {}).get(task_id)
        if not task:
            error(f"Task record not found for {task_id}")
        return task_id, task, self.tasks_dir / task["file"]

    def recent_updates(self, task_file: Path) -> list[dict[str, str]]:
        if not task_file.exists():
            return []
        text = task_file.read_text()
        entries: list[dict[str, str]] = []
        current_heading = ""
        in_change_log = False
        for raw_line in text.splitlines():
            line = raw_line.rstrip()
            if line.startswith("## "):
                in_change_log = line == "## Change Log"
                if not in_change_log and entries:
                    break
                continue
            if not in_change_log:
                continue
            if line.startswith("### "):
                current_heading = line[4:].strip()
                continue
            if line.startswith("- "):
                entries.append({"timestamp": current_heading, "text": line[2:].strip()})
        return entries[-5:]
