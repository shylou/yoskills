# Task Tracking Conventions

YOSkills defines recommended task tracking conventions for systematic development workflows.

## Supported Skills

| Skill | Alias | Tracking Support |
|-------|-------|------------------|
| bug-fix-workflow | `bfw` | ✅ Yes |
| code-optimizer | `co` | ✅ Yes |
| code-review-workflow | `crw` | No |
| code-standards-checker | `csc` | No |
| feature-dev-workflow | `fdw` | ✅ Yes |

## How It Works

### 1. Task Invocation

When you invoke a supported skill:

```
/skill code-optimizer
```

Recommended workflow:

1. **Get project context**:
   - Project name: inferred from working directory
   - Branch: `git branch --show-current || echo "main"`

2. **Check for existing tasks**:
   - Searches `~/.claude/projects/<encoded-git-root>/memory/tasks/`
   - Pattern: `{skill_alias}_{project}_*.md`

3. **Resume or create**:
   - **Existing task found**: Resume from the last recorded state
   - **No task found**: Create a new task document

You can use the helper script to apply the same conventions:

```bash
# Show the storage directory for the current project
./scripts/task-tracker.sh path

# Create a new task file from a built-in template
./scripts/task-tracker.sh init code-optimizer "Refactor request pipeline"

# Reuse the latest task for the current project and branch, or create one
./scripts/task-tracker.sh resume code-optimizer "Refactor request pipeline"

# Resolve the latest task for the current project and branch
./scripts/task-tracker.sh latest code-optimizer

# Mark the latest task as completed
./scripts/task-tracker.sh complete code-optimizer "Optimization finished"
```

### 2. Task Document Format

```markdown
# {SKILL_NAME} Task Document

## Metadata
- **Project**: {PROJECT_NAME}
- **Branch**: {BRANCH}
- **Created**: {YYYY-MM-DD}
- **Status**: 🔄 In Progress | ✅ Completed | ⏸️ Paused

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

## Notes
{ANY_ADDITIONAL_INFORMATION}
```

### 3. Naming Convention

Task documents follow this naming pattern:

```
{skill_alias}_{project_name}_{branch}_{date}.md
```

**Examples**:
- `co_myproject_main_20260320.md`
- `bfw_api-service_feature-auth_20260320.md`
- `fdw_dashboard_develop_20260320.md`

**Skill Aliases**:
| Skill | Alias |
|-------|-------|
| bug-fix-workflow | `bfw` |
| code-optimizer | `co` |
| feature-dev-workflow | `fdw` |

### 4. Task Lifecycle

```
┌─────────────────┐
│  Skill Invoked  │
└────────┬────────┘
         ↓
┌─────────────────┐
│ Check for       │
│ existing tasks  │
└────────┬────────┘
         ↓
    ┌────┴────┐
    ↓         ↓
┌───────┐ ┌──────────┐
│ Found │ │ Not Found│
└───┬───┘ └────┬─────┘
    ↓          ↓
┌───────┐ ┌──────────┐
│ Resume │ │ Create   │
│ Task   │ │ New Task │
└───┬───┘ └────┬─────┘
    └────┬────┘
         ↓
┌─────────────────┐
│ Execute Task    │
│ Update Progress │
└────────┬────────┘
         ↓
┌─────────────────┐
│ Conversation    │
│ Complete?       │
└────────┬────────┘
         ↓
    ┌────┴────┐
    ↓         ↓
┌───────┐ ┌──────────┐
│  Yes  │ │   No     │
│ Save  │ │ Continue │
│ Exit  │ │ Working  │
└───────┘ └──────────┘
```

### 5. Task Completion

A task is marked complete when:

1. **User requests completion**: User explicitly states the task is done
2. **All todos completed**: All items in the execution plan are checked off

The helper script can also mark the latest task as completed by updating the status field and appending a changelog entry.

### 6. Suggested Storage Location

```
~/.claude/projects/<encoded-git-root>/memory/tasks/
```

For this repository, the helper script resolves it to:

```
~/.claude/projects/-root-opendev-yoskills/memory/tasks/
```

**Why external storage?**
- Task documents are personal working notes, not project code
- Prevents git pollution
- Clear separation: external=personal tracking, internal=technical docs

## Templates

Reusable task templates are provided in the repository:

- `templates/task-tracking/bug-fix-workflow.md`
- `templates/task-tracking/code-optimizer.md`
- `templates/task-tracking/feature-dev-workflow.md`

Copy and adapt them when you want lightweight persistence without adding project files to git.

### First Invocation

```
User: /skill code-optimizer

Suggested assistant behavior:
🔍 Checking for existing tasks...
📝 No existing task found for project 'myapp'
📄 Creating new task: co_myapp_main_20260320.md

## Code Optimization Task Created
- Project: myapp
- Branch: main
- Status: 🔄 In Progress

Starting optimization analysis...
```

### Subsequent Invocation

```
User: /skill code-optimizer

Suggested assistant behavior:
🔍 Checking for existing tasks...
📓 Found existing task: co_myapp_main_20260320.md
📂 Resuming from: Phase 2 - Code Cleanup (3/5 complete)

Current status:
- ✅ Phase 1: Analysis complete
- 🔄 Phase 2: Code cleanup (60% complete)
- ⏳ Phase 3: Standards check (pending)

Continue with code cleanup?
```

## Task Document Template

Copy this template for new task tracking implementations:

```markdown
# {SKILL_NAME} Task Document

## Metadata
- **Project**: {PROJECT_NAME}
- **Branch**: {BRANCH}
- **Created**: {DATE}
- **Status**: 🔄 In Progress

## Task Overview
{BRIEF_DESCRIPTION}

## Execution Plan

### Phase 1: {PHASE_NAME}
- [ ] Task 1.1
- [ ] Task 1.2

### Phase 2: {PHASE_NAME}
- [ ] Task 2.1

## Progress Tracking
| Phase | Progress | Status |
|-------|----------|--------|
| Phase 1 | 0/2 | ⏳ |
| Phase 2 | 0/1 | ⏳ |

## Change Log

### {DATE} Start
- Created task document
- Started Phase 1

## Notes
{ADDITIONAL_NOTES}
```
