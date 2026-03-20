# Task Tracking System

YOSkills includes a built-in task tracking system for systematic development workflows.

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

The skill performs the following checks:

1. **Get project context**:
   - Project name: inferred from working directory
   - Branch: `git branch --show-current || echo "main"`

2. **Check for existing tasks**:
   - Searches `~/.claude/projects/-root-opendev/memory/tasks/`
   - Pattern: `{skill_alias}_{project}_*.md`

3. **Resume or create**:
   - **Existing task found**: Loads task document, resumes from last state
   - **No task found**: Creates new task document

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

### 6. Storage Location

```
~/.claude/projects/-root-opendev/memory/tasks/
```

**Why external storage?**
- Task documents are personal working notes, not project code
- Prevents git pollution
- Clear separation: external=personal tracking, internal=technical docs

## Usage Example

### First Invocation

```
User: /skill code-optimizer

YOSkills:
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

YOSkills:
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
