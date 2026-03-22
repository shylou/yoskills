# YOSkills - Coding Skills Collection

A collection of Claude Code skills for systematic software development workflows, including bug fixing, code optimization, standards checking, and feature development.

## Overview

YOSkills provides a set of workflow-oriented skills for Claude Code that improve development consistency with structured processes and best-practice guidance.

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

### Task Tracker Helper

```bash
# Show task directory for the current project
./scripts/task-tracker.sh path

# Create a task document from a built-in template
./scripts/task-tracker.sh init code-optimizer "Refactor request pipeline"

# Reuse the latest task for the current project + branch, or create one if missing
./scripts/task-tracker.sh resume code-optimizer "Refactor request pipeline"

# Find the latest task for the current project + branch
./scripts/task-tracker.sh latest code-optimizer

# Mark the latest task as completed
./scripts/task-tracker.sh complete code-optimizer "Optimization finished"
```

### Manual Install

```bash
# Copy skills to Claude skills directory
cp -r skills/* ~/.claude/skills/

# Verify installation
ls ~/.claude/skills/ | grep -E "bug-fix|code-optimizer|code-standards|feature-dev"
```

The repository also includes [skills/SKILLS_INDEX.md](/root/opendev/yoskills/skills/SKILLS_INDEX.md), which documents the intended alias mapping for environments that support index-based skill lookup.

## Task Tracking

YOSkills includes task tracking conventions for the following skills:

- `bug-fix-workflow` (bfw)
- `code-optimizer` (co)
- `feature-dev-workflow` (fdw)

### How Task Tracking Works

When you invoke a supported skill:

1. **Check for existing tasks**: If you adopt the convention, check for unfinished task documents
2. **Resume or create**: If a task exists, resume it; otherwise, create a new one
3. **Update progress**: Update the task document after major progress changes
4. **Task completion**: Mark tasks complete when:
   - User requests completion
   - All todo items are completed

### Task Document Format

Task documents are named: `{skill_alias}_{project}_{branch}_{date}.md`

Example: `co_myproject_main_20260320.md`

Suggested storage location pattern: `~/.claude/projects/<encoded-git-root>/memory/tasks/`

For this repository, the helper script resolves it to:

`~/.claude/projects/-root-opendev-yoskills/memory/tasks/`

Reusable task templates are available in:

- `templates/task-tracking/bug-fix-workflow.md`
- `templates/task-tracking/code-optimizer.md`
- `templates/task-tracking/feature-dev-workflow.md`

You can also use `./scripts/task-tracker.sh` to create and locate task files using the same conventions.

Use `./scripts/task-tracker.sh path` to print the exact directory for your current project checkout.

### Task Document Structure

```markdown
# {Skill Name} 任务文档

## 元数据
- **项目**: {项目名称}
- **分支**: {git分支}
- **创建日期**: {YYYY-MM-DD}
- **状态**: 🔄 进行中 | ✅ 已完成 | ⏸️ 暂停

## 任务概述
{用户需求的简要描述}

## 执行计划
### 阶段1: {阶段名称}
- [ ] 任务1.1
- [x] 任务1.2

## 进度跟踪
| 阶段 | 进度 | 状态 |
|------|------|------|
| 阶段1 | 1/2 | 🔄 |

## 变更记录
### 2026-03-20 14:30
- ✅ 完成任务1.2
- 🔄 开始任务1.3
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
│   └── task-tracker.sh       # Task tracking helper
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
