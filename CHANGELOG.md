# Changelog

All notable changes to YOSkills will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-03-20

### Added
- Initial release of YOSkills collection
- **bug-fix-workflow** skill - Systematic bug fixing workflow
- **code-optimizer** skill - Multi-dimensional code optimization
- **code-review-workflow** skill - Code review workflow with systematic analysis
- **code-standards-checker** skill - Code standards verification
- **feature-dev-workflow** skill - Feature development workflow
- Task tracking system for coding skills
- Installation script (`scripts/install.sh`)
- Comprehensive README documentation
- Task tracking guide (`TASK_TRACKING.md`)

### Notes
- Initial release focused on workflow-oriented skill documentation and installation support
- Task tracking was documented as a convention, but not fully implemented as executable tooling in this release

### Skills Documentation
- Each skill includes comprehensive `SKILL.md` documentation
- Code review integration guides
- Type definitions and guards
- Integration scripts

## [Unreleased]

### Added
- Task tracking helper script: `scripts/task-tracker.sh`
- Project scan helper script: `scripts/project-scan.sh`
- Review prep helper script: `scripts/review-prep.sh`
- Optimizer prep helper script: `scripts/optimizer-prep.sh`
- Task summary renderer script: `scripts/render-task-summary.sh`
- Reusable task templates under `templates/task-tracking/`
- Skills index file: `skills/SKILLS_INDEX.md`
- Codex installation wrapper: `scripts/install-codex.sh`
- Task tracking schemas under `schemas/`

### Changed
- Clarified task tracking as repository conventions plus helper tooling instead of implicit built-in automation
- Updated README and task tracking documentation to match actual repository behavior
- Upgraded task tracking to an index-driven V2 design with compact `_index.json` state and structured task metadata
- Expanded task-tracker commands to support `current`, `pause`, `block`, and `cancel`
- Installed a shared `.yoskills` helper bundle alongside skills so task tracking and project scanning work after installation
- Added compact task summary rendering so new conversations can recover active work without reading full task documents
- Migrated helper implementations from shell-heavy logic to Python while keeping shell entrypoints as thin wrappers
- Refined `code-review-workflow` so it recommends next steps instead of claiming mandatory automatic optimizer chaining
- Refined `code-review-workflow` further so standards checks are built in by default and `code-standards-checker` is only invoked explicitly for deeper standards-heavy review
- Fixed Markdown code block rendering issues in workflow skill documents
- Added Codex-compatible YAML frontmatter to skill definitions
- Added shared language and implementation contracts to execution-oriented skills so standards, tests, and delivery completeness are evaluated during implementation instead of being deferred to review

### Fixed
- Fixed `scripts/install.sh restore` so both `restore <skill> <backup>` and `restore <backup>` work as documented
- Fixed restore pre-backup logic by correcting the misspelled `CLAUDE_SKILLS_DIR` variable
- Fixed install script error handling for backup creation and `SKILLS_INDEX.md` copy failures
- Added support for overriding the install target with `CLAUDE_SKILLS_DIR`
- Fixed task tracking documentation paths so they match the encoded git-root directory used by the helper script
- Fixed task template rendering for summaries containing shell- or regex-significant characters such as `/` and `&`
- Fixed metadata updates so task headers stay synchronized with index state
- Fixed task lifecycle behavior so completed or cancelled tasks are not incorrectly resumed as active work
- Fixed installed skill guidance so helper scripts are available after copying to Claude/Codex skill directories
- Fixed helper implementation sprawl by removing complex shell data-processing logic from helper entrypoints
- Removed stale task-tracking guidance from `bug-fix-workflow` and stale helper-path/auto-fix semantics from `code-review-workflow`

### Verified
- Validated `scripts/install.sh` and `scripts/task-tracker.sh` with shell syntax checks
- Validated `scripts/project-scan.sh` with shell syntax checks
- Validated `scripts/review-prep.sh` and `scripts/optimizer-prep.sh` with shell syntax checks
- Validated `scripts/render-task-summary.sh` with shell syntax checks
- Verified task tracking helper commands: `init`, `resume`, `current`, `note`, `pause`, `block`, `cancel`, `latest`, `list`, `complete`, and `path`
- Verified installation flow in a temporary target directory, including skill copy and `SKILLS_INDEX.md` installation
- Verified V2 task tracking lifecycle in a temporary HOME directory, including state transitions and `_index.json` updates

### Planned
- Additional coding skills
- Optional alias validation against the actual host Codex/Claude environment
- Further task tracking enhancements such as richer status management or dependency tracking
