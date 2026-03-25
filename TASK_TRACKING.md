# Task Tracking System

YOSkills uses a lightweight task tracking system for systematic development workflows.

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
   - Reads `~/.claude/projects/<encoded-git-root>/memory/tasks/_index.json`
   - Restores the current `active` task for the skill when present

3. **Capture project facts**:
   - Run `project-scan.sh` to collect repo root, branch, changed files, language hints, and config files
   - Prefer this lightweight scan before pulling large file contents into the prompt

4. **Resume or create**:
   - **Existing active task found**: Resume from the recorded phase and next action
   - **No active task found**: Create a new task document and register it in the index

You can use the helper script to apply the same conventions:

```bash
# Show the storage directory for the current project
./scripts/task-tracker.sh path

# Capture lightweight project facts before deeper analysis
./scripts/project-scan.sh --format json

# Collect review or optimization candidates with structured output
./scripts/review-prep.sh --format json
./scripts/optimizer-prep.sh --format json

# Recover the active task with a compact summary
./scripts/render-task-summary.sh code-optimizer --format markdown

# Reuse the active task for this skill, or create one
./scripts/task-tracker.sh resume code-optimizer "Refactor request pipeline"

# Show the active task summary
./scripts/task-tracker.sh current code-optimizer

# Save progress and update structured state
./scripts/task-tracker.sh note code-optimizer "Finished cleanup phase" \
  --phase "Phase 2: Cleanup" \
  --next "Run standards checks on modified files"

# Pause or block the current task if it cannot proceed
./scripts/task-tracker.sh pause code-optimizer "Waiting for design clarification"
./scripts/task-tracker.sh block code-optimizer "Waiting for upstream dependency"

# Resolve, inspect, or review history
./scripts/task-tracker.sh complete code-optimizer "Optimization finished"
./scripts/task-tracker.sh latest code-optimizer
./scripts/task-tracker.sh list code-optimizer
```

After installation, the same helpers are available from the installed skill bundle:

```bash
~/.claude/skills/.yoskills/scripts/project-scan.sh --format json
~/.claude/skills/.yoskills/scripts/review-prep.sh --format json
~/.claude/skills/.yoskills/scripts/optimizer-prep.sh --format json
~/.claude/skills/.yoskills/scripts/render-task-summary.sh code-optimizer --format markdown
~/.claude/skills/.yoskills/scripts/task-tracker.sh current code-optimizer
```

### 2. Task Document Format

```markdown
# {SKILL_NAME} Task Document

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

## Notes
{ANY_ADDITIONAL_INFORMATION}
```

### 3. Naming Convention

Task documents follow this naming pattern:

```
{skill_alias}_{date}_{sequence}.md
```

**Examples**:
- `co_20260323_001.md`
- `co_20260323_002.md`
- `bfw_20260323_001.md`
- `fdw_20260323_001.md`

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
│ Read active task│
│ from _index.json│
└────────┬────────┘
         ↓
    ┌────┴────┐
    ↓         ↓
┌───────┐ ┌──────────┐
│ Active│ │ None     │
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
│ Update State    │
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

The helper script supports these state transitions:

- `resume`: restore the current `active` task for the skill, or create a new one
- `note`: update `Current Phase`, `Next Action`, `Resume Prompt`, and `Updated`
- `pause`: mark the task as `paused`
- `block`: mark the task as `blocked` with resolution `blocked_external`
- `cancel`: mark the task as `cancelled` with resolution `wont_do`
- `complete`: mark the task as `completed` with resolution `done`

A task is typically marked complete when:

1. **User requests completion**: User explicitly states the task is done
2. **All todos completed**: All items in the execution plan are checked off

The helper script can also:
- Append progress notes to the active task
- Update `Current Phase`, `Next Action`, `Resume Prompt`, and `Status`
- Mark terminal tasks as completed or cancelled and remove them from the active index

### 6. Suggested Storage Location

```
~/.claude/projects/<encoded-git-root>/memory/tasks/
```

For this repository, the helper script resolves it to:

```
~/.claude/projects/-root-opendev-yoskills/memory/tasks/
```

Files stored there:
- `_index.json`: compact state used for fast task restore
- `{task_id}.md`: detailed task document with metadata, plan, and changelog

The index is intentionally small so a new conversation can restore task state by reading:

1. `_index.json`
2. The active task header
3. The task body only when deeper context is needed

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
🔍 Checking active task index...
📝 No active task found for skill 'code-optimizer'
📄 Creating new task: co_20260323_001.md

## Code Optimization Task Created
- Status: active
- Current phase: Phase 1: Baseline Analysis
- Next action: Identify optimization scope and choose priority areas
- Resume prompt: Continue from Phase 1: Baseline Analysis. Next: Identify optimization scope and choose priority areas.

Starting optimization analysis...
```

### Subsequent Invocation

```
User: /skill code-optimizer

Suggested assistant behavior:
🔍 Checking active task index...
📓 Found active task: co_20260323_001.md
📂 Resuming from: Phase 2 - Code Cleanup (3/5 complete)

Current status:
- Status: active
- Current phase: Phase 2: Cleanup
- Next action: Run standards checks on modified files
- Resume prompt: Continue from Phase 2: Cleanup. Next: Run standards checks on modified files.

Continue with code cleanup?
```
