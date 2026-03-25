---
name: code-optimizer
description: Multi-dimensional code optimization workflow. Use when a user wants to improve performance, readability, maintainability, security, logging, cleanup, or general code quality.
---

# Code Optimizer

Use this skill when the user wants systematic code optimization rather than a one-off edit.

## First Response Contract

Your first response after loading this skill must initialize workflow state before any code analysis or edits.

- Do not propose fixes yet.
- Do not edit files yet.
- Do not start optimization steps yet.
- First resolve the helper path, run `project-scan.sh`, run `optimizer-prep.sh`, run `task-tracker.sh resume ...`, and if resuming an existing task, run `render-task-summary.sh`.
- Only after those commands succeed may you analyze code deeply or modify files.

## Use Cases

- Comprehensive code optimization across multiple dimensions
- Performance bottleneck analysis and remediation
- Readability and maintainability refactors
- Code cleanup and standards alignment
- Security, logging, and robustness improvements

## Required Startup Workflow

Before making any code changes, you MUST complete these steps in order.

1. Resolve the helper path.
   - Prefer `$HOME/.claude/skills/.yoskills/scripts/` when it exists.
   - Otherwise use `$HOME/.codex/skills/.yoskills/scripts/` when it exists.
   - Only when working inside the `yoskills` repository itself, use `./scripts/`.
2. Run `project-scan.sh --format json` with the resolved helper path.
3. Run `optimizer-prep.sh --format json` with the resolved helper path.
4. Run `task-tracker.sh resume code-optimizer "<optimization goal>"` with the resolved helper path.
5. If the task already existed, run `render-task-summary.sh code-optimizer --format markdown` with the resolved helper path.
6. Only after task tracking is initialized may you inspect files deeply, propose edits, or modify code.

Never start editing files immediately after loading this skill.
If you skipped any startup step, stop and run it first.

## Required Runtime Behavior

- Treat task tracking as mandatory workflow state, not optional documentation.
- Use `task-tracker.sh current code-optimizer` when you need a quick state check.
- After each meaningful milestone, run:
  `task-tracker.sh note code-optimizer "<progress note>" --phase "<current phase>" --next "<next action>"`
- If work cannot continue, run one of:
  - `task-tracker.sh pause code-optimizer "<reason>"`
  - `task-tracker.sh block code-optimizer "<reason>"`
  - `task-tracker.sh cancel code-optimizer "<reason>"`
- When optimization is verified and complete, run:
  `task-tracker.sh complete code-optimizer "<completion note>"`

## Language Contract

Unless there is a clear product, localization, or repository-specific requirement:

- Write source-code comments in English.
- Write log messages in English.
- Keep internal identifiers and developer-facing code text in English.
- Use Chinese in assistant replies when the user is communicating in Chinese.
- Only introduce Chinese into code when the file is intentionally user-facing, localized, or the user explicitly asks for it.

## Implementation Contract

Any code change made under this skill should aim to satisfy standards and completeness requirements before review, not after review.

- Meet code standards during implementation instead of leaving obvious cleanup for review.
- Evaluate test impact for every behavior-adjacent change.
- If logic, branching, validation, error handling, or public interfaces change, add or update tests unless there is a clear reason not to.
- If tests are not added, explain why.
- Evaluate whether docs, config examples, changelog notes, or rollout guidance also need updates.
- Prefer behavior-preserving improvements unless the user explicitly asks for functional change.
- Run the smallest relevant verification steps before concluding the task, and explicitly state what could not be verified.

## Execution Priorities

Optimize in this order unless the user asks otherwise:

1. Correctness and safety
2. Tests and verification gaps
3. Performance bottlenecks
4. Maintainability and readability
5. Cleanup, standards, and low-risk polish

## Optimization Dimensions

Review only the dimensions relevant to the codebase and request:

- Performance
- Readability
- Maintainability
- Security
- Error handling and robustness
- Logging
- Cleanup
- Standards compliance

## Output Expectations

When using this skill:

- State the current phase and next action before major edits.
- Prefer small, verifiable changes over wide speculative refactors.
- Explain why a change is worth making, not just what to change.
- If tests or checks cannot be run, say so explicitly.
- End with verification status and any remaining risks.

## References

Detailed optimization patterns and longer examples are intentionally kept out of this file so the startup workflow remains prominent.

- See [references/optimization-patterns.md](/root/opendev/yoskills/skills/code-optimizer/references/optimization-patterns.md) for detailed optimization heuristics and examples.
