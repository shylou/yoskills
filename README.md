# YOSkills - Coding Skills Collection

A collection of Claude Code skills for systematic software development workflows, including bug fixing, code optimization, standards checking, and feature development.

## Overview

YOSkills provides a set of workflow-oriented skills for Claude Code that improve development consistency with structured processes and best-practice guidance.

## Workflow Principles

The current skill set follows a few shared engineering rules:

- Task-tracked implementation skills initialize workflow state before editing code.
- Code comments, log messages, and other developer-facing code text default to English unless there is a clear localization or product requirement.
- User-facing assistant replies may use Chinese when the user is communicating in Chinese.
- Bug fix, feature, and optimization workflows try to satisfy standards and completeness requirements during implementation instead of leaving obvious issues for code review.
- Review should primarily validate risk, quality, and remaining gaps rather than trigger avoidable rework.

## Included Skills

| Skill | Description | Alias | Task Tracking |
|-------|-------------|-------|---------------|
| **bug-fix-workflow** | Systematic bug fixing from discovery to deployment | `bfw` | ✅ |
| **code-optimizer** | Multi-dimensional code optimization (8 dimensions) | `co` | ✅ |
| **code-review-workflow** | Code review workflow with systematic analysis | `crw` | No |
| **code-standards-checker** | Code standards and linting verification | `csc` | No |
| **feature-dev-workflow** | Feature development from requirements to deployment | `fdw` | ✅ |

## Installation

### Quick Install

```bash
cd /root/opendev/yoskills
./scripts/install.sh
```

### Install To Codex

```bash
cd /root/opendev/yoskills
./scripts/install-codex.sh
```

Codex compatibility notes:

- Codex skills are installed to `~/.codex/skills` by default
- YOSkills `SKILL.md` files now include Codex-compatible YAML frontmatter
- Helper scripts and templates are installed to `<skills-root>/.yoskills/`
- Alias support still depends on the host environment; full skill names are the safe default

### Task Tracker Helper

```bash
# Show task directory for the current project
./scripts/task-tracker.sh path

# Capture lightweight project facts before deeper analysis
./scripts/project-scan.sh --format json

# Prepare review or optimization candidates
./scripts/review-prep.sh --format json
./scripts/optimizer-prep.sh --format json

# Render a compact recovery summary for the active task
./scripts/render-task-summary.sh code-optimizer --format markdown

# Resume the active task for this skill, or create a new one if none exists
./scripts/task-tracker.sh resume code-optimizer "Refactor request pipeline"

# Show the current active task
./scripts/task-tracker.sh current code-optimizer

# Update progress, phase, and next action
./scripts/task-tracker.sh note code-optimizer "Finished cleanup phase" \
  --phase "Phase 2: Cleanup" \
  --next "Run standards checks on modified files"

# Pause or block the current task when needed
./scripts/task-tracker.sh pause code-optimizer "Waiting for product decision"
./scripts/task-tracker.sh block code-optimizer "Waiting for upstream fix"

# Mark the active task as completed
./scripts/task-tracker.sh complete code-optimizer "Optimization finished"

# Review the most recent task or list task history
./scripts/task-tracker.sh latest code-optimizer
./scripts/task-tracker.sh list code-optimizer
```

After installation, the same helpers are available from the installed bundle:

```bash
~/.claude/skills/.yoskills/scripts/project-scan.sh --format json
~/.claude/skills/.yoskills/scripts/review-prep.sh --format json
~/.claude/skills/.yoskills/scripts/optimizer-prep.sh --format json
~/.claude/skills/.yoskills/scripts/render-task-summary.sh code-optimizer --format markdown
~/.claude/skills/.yoskills/scripts/task-tracker.sh resume code-optimizer "Refactor request pipeline"
```

### Manual Install

```bash
# Copy skills to Claude skills directory
cp -r skills/* ~/.claude/skills/

# Create the helper bundle used by task tracking and project scanning
mkdir -p ~/.claude/skills/.yoskills/scripts ~/.claude/skills/.yoskills/templates ~/.claude/skills/.yoskills/schemas
cp scripts/task-tracker.sh ~/.claude/skills/.yoskills/scripts/
cp scripts/task-tracker.py ~/.claude/skills/.yoskills/scripts/
cp scripts/project-scan.sh ~/.claude/skills/.yoskills/scripts/
cp scripts/project-scan.py ~/.claude/skills/.yoskills/scripts/
cp scripts/review-prep.sh ~/.claude/skills/.yoskills/scripts/
cp scripts/review-prep.py ~/.claude/skills/.yoskills/scripts/
cp scripts/optimizer-prep.sh ~/.claude/skills/.yoskills/scripts/
cp scripts/optimizer-prep.py ~/.claude/skills/.yoskills/scripts/
cp scripts/render-task-summary.sh ~/.claude/skills/.yoskills/scripts/
cp scripts/render-task-summary.py ~/.claude/skills/.yoskills/scripts/
cp scripts/task_tracker_lib.py ~/.claude/skills/.yoskills/scripts/
cp -r templates/task-tracking ~/.claude/skills/.yoskills/templates/
cp -r schemas/. ~/.claude/skills/.yoskills/schemas/

# Verify installation
ls ~/.claude/skills/ | grep -E "bug-fix|code-optimizer|code-standards|feature-dev"
ls ~/.claude/skills/.yoskills/scripts/
```

The repository also includes [skills/SKILLS_INDEX.md](/root/opendev/yoskills/skills/SKILLS_INDEX.md), which documents the intended alias mapping for environments that support index-based skill lookup.

## Task Tracking

YOSkills includes task tracking conventions for the following skills:

- `bug-fix-workflow` (bfw)
- `code-optimizer` (co)
- `feature-dev-workflow` (fdw)

### How Task Tracking Works

When you invoke a supported skill, the recommended flow is:

1. **Read the compact index**: Check `~/.claude/projects/<encoded-git-root>/memory/tasks/_index.json`
2. **Capture cheap project facts**: Use `project-scan.sh` to gather repo root, branch, changed files, languages, and config files without burning prompt tokens
3. **Collect task-specific candidates**: Use `review-prep.sh` or `optimizer-prep.sh` to gather low-cost review/optimization hints before reading large files
4. **Render a compact task summary**: Use `render-task-summary.sh` to recover the active task with a few lines of context instead of reading the full document
5. **Resume or create**: If the skill already has an `active` task, resume it; otherwise, create a new one
6. **Update structured state**: Keep `Current Phase`, `Next Action`, `Resume Prompt`, and `Status` fresh as work progresses
7. **Close the task deliberately**: Mark it `completed`, `paused`, `blocked`, or `cancelled` when the situation changes

The index keeps restore fast and cheap in token usage. Most new conversations only need the compact index and the task header, not the full task history.

### Task Document Format

Task documents are named:

`{skill_alias}_{date}_{sequence}.md`

Examples:
- `co_20260323_001.md`
- `bfw_20260323_001.md`
- `fdw_20260323_002.md`

Suggested storage location pattern: `~/.claude/projects/<encoded-git-root>/memory/tasks/`

For this repository, the helper script resolves it to:

`~/.claude/projects/-root-opendev-yoskills/memory/tasks/`

Reusable task templates are available in:

- `templates/task-tracking/bug-fix-workflow.md`
- `templates/task-tracking/code-optimizer.md`
- `templates/task-tracking/feature-dev-workflow.md`

You can also use `./scripts/project-scan.sh`, `./scripts/review-prep.sh`, `./scripts/optimizer-prep.sh`, `./scripts/render-task-summary.sh`, and `./scripts/task-tracker.sh` to gather context, collect candidates, recover the active task cheaply, create, resume, and update task files using the same conventions.

Use `./scripts/task-tracker.sh path` to print the exact directory for your current project checkout.

Use `./scripts/task-tracker.sh current [skill]` to inspect the active task.

Use `./scripts/task-tracker.sh note <skill> "<progress note>" --phase "<phase>" --next "<next action>"` to update the active task state.

Use `./scripts/task-tracker.sh pause|block|cancel <skill> "<note>"` when the task should stop being active for a reason other than completion.

### Task Document Structure

```markdown
# {Skill Name} Task Document

## Metadata
- **Task ID**: {TASK_ID}
- **Skill**: {SKILL_NAME}
- **Project**: {PROJECT_NAME}
- **Branch**: {BRANCH}
- **Created**: {YYYY-MM-DD}
- **Status**: active | paused | blocked | completed | cancelled
- **Resolution**:
- **Current Phase**: {CURRENT_PHASE}
- **Updated**: {UPDATED_AT}
- **Next Action**: {NEXT_ACTION}
- **Resume Prompt**: {RESUME_PROMPT}
- **Exit Criteria**: {EXIT_CRITERIA}

## Task Overview
{BRIEF_DESCRIPTION}

## Execution Plan
### Phase 1: {PHASE_NAME}
- [ ] Task 1.1
- [x] Task 1.2

## Progress Tracking
| Phase | Progress | Status |
|-------|----------|--------|
| Phase 1 | 1/2 | 🔄 |

## Change Log
### 2026-03-20 14:30
- ✅ Completed task 1.2
- 🔄 Started task 1.3
```

## Usage Examples

### Bug Fix Workflow

```
/skill bug-fix-workflow

我发现一个Bug：用户登录后无法访问个人设置页面

环境信息：
- 版本：v2.1.0
- 错误日志：[粘贴日志]
- 复现步骤：[描述步骤]
```

### Code Optimizer

```
/skill code-optimizer

请帮我全面优化这段代码，涵盖所有维度

[粘贴代码]
```

### Code Standards Checker

```
/skill code-standards-checker

请检查这段代码是否符合规范

[粘贴代码]
```

### Code Review Workflow

```
/skill code-review-workflow

请帮我审查这段代码

[粘贴代码]

审查重点：
- 安全性
- 性能
- 可读性
```

### Feature Development Workflow

```
/skill feature-dev-workflow

我需要开发一个新功能：用户个人资料编辑

需求：
- 用户可以修改昵称、头像
- 变更需要审核
- 支持撤销更改
```

## Skill Aliases

If your Claude setup supports skill aliases or an index file, you can use shortened aliases such as:

- `/skill bfw` → Bug Fix Workflow
- `/skill co` → Code Optimizer
- `/skill crw` → Code Review Workflow
- `/skill csc` → Code Standards Checker
- `/skill fdw` → Feature Development Workflow

## Configuration

Skills can be configured by editing their respective `SKILL.md` files:

```bash
# Edit skill configuration
vim ~/.claude/skills/code-optimizer/SKILL.md
```

## Project Structure

```
yoskills/
├── skills/                    # Skill definitions
│   ├── bug-fix-workflow/
│   ├── code-optimizer/
│   ├── code-review-workflow/
│   ├── code-standards-checker/
│   └── feature-dev-workflow/
├── scripts/                   # Utility scripts
│   ├── install.sh            # Installation script
│   ├── install-codex.sh      # Codex installation wrapper
│   ├── optimizer-prep.sh     # Optimization candidate collector
│   ├── project-scan.sh       # Lightweight repository fact collector
│   ├── render-task-summary.sh # Compact task recovery renderer
│   ├── review-prep.sh        # Code review fact collector
│   └── task-tracker.sh       # Task tracking helper
├── schemas/                  # Machine-readable task tracking contracts
├── templates/                # Task document templates
│   └── task-tracking/
├── TASK_TRACKING.md          # Task tracking guide
├── README.md                  # This file
└── CHANGELOG.md              # Version history
```

## Version

Current version: **1.0.0**
当前版本：**1.0.0**

See [CHANGELOG.md](CHANGELOG.md) for version history.
查看 [CHANGELOG.md](CHANGELOG.md) 了解版本历史。

## License

MIT License

## Contributing

To add new skills or improve existing ones:

1. Create a new skill directory under `skills/`
2. Add a `SKILL.md` file with skill documentation
3. Add `SKILL_CN.md` for Chinese documentation (optional)
4. Update the installation script if needed
5. Update this README

Note: if you add aliases or task-tracking automation, keep the documentation aligned with the actual implementation.

## Support

For issues or questions:
- Check individual skill `SKILL.md` files for detailed documentation
- Review task tracking docs in `TASK_TRACKING.md`
