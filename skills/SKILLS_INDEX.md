# YOSkills Index

This index documents the skills included in YOSkills and their recommended short aliases.

## Skills

| Skill | Alias | Purpose |
|-------|-------|---------|
| `bug-fix-workflow` | `bfw` | Systematic bug fixing from issue discovery to verification |
| `code-optimizer` | `co` | Multi-dimensional code optimization |
| `code-review-workflow` | `crw` | Structured code review with scoring and next-step guidance |
| `code-standards-checker` | `csc` | Code standards and best-practice checking |
| `feature-dev-workflow` | `fdw` | End-to-end feature development workflow |

## Usage

Use the full skill name by default:

```text
/skill bug-fix-workflow
/skill code-optimizer
```

If your Claude environment supports alias resolution through an index, the following short forms are intended to map to the same skills:

```text
/skill bfw
/skill co
/skill crw
/skill csc
/skill fdw
```

## Notes

- Alias support depends on the host environment.
- If aliases are not recognized, use the full skill name.
- Keep this file aligned with `scripts/install.sh` and `README.md`.
