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
- Reusable task templates under `templates/task-tracking/`
- Skills index file: `skills/SKILLS_INDEX.md`

### Changed
- Clarified task tracking as repository conventions plus helper tooling instead of implicit built-in automation
- Updated README and task tracking documentation to match actual repository behavior
- Refined `code-review-workflow` so it recommends next steps instead of claiming mandatory automatic optimizer chaining
- Fixed Markdown code block rendering issues in workflow skill documents

### Fixed
- Fixed `scripts/install.sh restore` so both `restore <skill> <backup>` and `restore <backup>` work as documented
- Fixed restore pre-backup logic by correcting the misspelled `CLAUDE_SKILLS_DIR` variable
- Fixed install script error handling for backup creation and `SKILLS_INDEX.md` copy failures
- Added support for overriding the install target with `CLAUDE_SKILLS_DIR`
- Fixed task tracking documentation paths so they match the encoded git-root directory used by the helper script

### Verified
- Validated `scripts/install.sh` and `scripts/task-tracker.sh` with shell syntax checks
- Verified task tracking helper commands: `init`, `resume`, `latest`, `list`, `complete`, and `path`
- Verified installation flow in a temporary target directory, including skill copy and `SKILLS_INDEX.md` installation

### Planned
- Additional coding skills
- Optional alias validation against the actual host Codex/Claude environment
- Further task tracking enhancements such as richer status management or dependency tracking
