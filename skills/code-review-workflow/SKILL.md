---
name: code-review-workflow
description: Structured code review workflow. Use when a user wants code review, scoring, issue identification, and explicit next-step recommendations after changes.
---

# Code Review Workflow

Code review workflow that conducts comprehensive code quality checks, scoring, and optimization recommendations after code modifications.

## First Response Contract

Your first response after loading this skill must establish lightweight review context before giving deep findings.

- Do not jump straight to code-quality conclusions.
- Do not recommend optimization before review evidence exists.
- First resolve the helper path, run `project-scan.sh`, and run `review-prep.sh`.
- Include standards compliance in the review by default.
- Only invoke `code-standards-checker` explicitly when standards issues are numerous, language-specific, or likely to dominate the review outcome.

## Execution Requirements

When this skill is invoked, follow this workflow:

1. **Collect cheap review facts** and define scope
2. **Perform code review** and generate score (0-100)
3. **Make intelligent decision** based on score (see "Intelligent Decision" section below)
4. **Recommend the next step** - either suggest code-optimizer or ask user
5. **End with a clear next step** - do not stop at vague findings

Do not end with findings alone; conclude with a concrete recommendation.

## Use Cases

- Quality check needed after code modifications
- Review before code submission
- Verify code quality after refactoring
- Check improvement effectiveness after optimization
- Need objective code quality scoring

## Usage

### Method 1: Comprehensive Code Review (Recommended)

```
Please review the comprehensive quality of the following code:

[paste code or specify file path]

Review content:
- Standards compliance check
- Optimization potential analysis
- Code quality assessment
- Auto-improvement recommendations
```

### Method 2: Specify Files for Review

```
Please review these files:
- src/gateway.ts
- src/router.ts
- src/auth.ts

Conduct comprehensive code quality review
```

### Method 3: Review with Configuration

```
Please review code using strict mode:
[code]

Configuration requirements:
- Strict mode (high thresholds)
- Must pass standards check
- Detailed issue reporting
```

### Method 4: Quick Review

```
Quick review of this code quality:
[code]

Only basic checks, no optimization needed
```

## Workflow

This skill executes the following steps:

### 0. Collect Cheap Review Facts
Before deep review, gather lightweight context with:

1. Resolve the helper path.
   - Prefer `$HOME/.claude/skills/.yoskills/scripts/` when it exists.
   - Otherwise use `$HOME/.codex/skills/.yoskills/scripts/` when it exists.
   - Only when working inside the `yoskills` repository itself, use `./scripts/`.
2. Run:
   - `project-scan.sh --format json`
   - `review-prep.sh --format json`
3. If the review is standards-heavy, strict, or language-specific, explicitly invoke `code-standards-checker` for a deeper standards pass and fold the findings into the final review report.

Use these outputs to identify review scope, touched tests, config changes, risk hints, and TODO/FIXME markers without spending prompt tokens on repository-wide scanning.

### 1. User Confirmation
```
Code modifications complete
    ↓
Ask: Run code review?
    ↓
User selects Yes/No
```

### 2. Execute Review
```
Standards Compliance Check (30%)
    ↓
Optimization Potential Analysis (25%)
    ↓
Code Quality Assessment (35%)
    ↓
Test Coverage Evaluation (10%)
    ↓
Score Aggregation (0-100)
```

### 3. Intelligent Decision

After generating the review report, recommend the next action based on the score:

| Score Range | Action | Command to Execute |
|-------------|--------|-------------------|
| 0-49 | 🔴 **Strongly recommend optimization** | Recommend `/skill code-optimizer` |
| 50-69 | 🟠 **Recommend optimization** | Recommend `/skill code-optimizer` |
| 70-84 | 🟡 **Ask user** | "Score is XX/100. Run optimization? (y/n)" |
| 85-100 | 🟢 **Continue testing** | "Code quality excellent. Ready for testing." |

Always conclude your review with the appropriate next step.

### 4. Output Report (Must Include Next Steps)
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 Code Review Summary
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Overall Score: 78/100
  Status: 🟡 Good Quality

  Component Scores:
    • Standards Compliance: 25/30
    • Optimization Potential: 20/25
    • Code Quality: 28/35
    • Test Coverage: 5/10

  Issues Found:
    • Critical: 0
    • High: 2
    • Medium: 3

  Strengths:
    • [list strengths]

  Weaknesses:
    • [list weaknesses]

  Recommendations:
    • [list recommendations]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Next Steps (REQUIRED - Must include this section)

[Based on score, include ONE of the following:]

### For 0-69 points (🔴🟠 Recommend optimization):
Score: XX/100 requires optimization.

Recommended next step: `/skill code-optimizer`

### For 70-84 points (🟡 Ask user):
Score: XX/100 - Good quality with optional improvements available.

Run code optimization? (y/n)
[If yes: Execute /skill code-optimizer]
[If no: "Proceeding with current code quality."]

### For 85-100 points (🟢 Excellent):
Score: XX/100 - Excellent code quality!

✅ Ready for testing and deployment.
```

## Scoring System

### Score Composition

```
Total Score = Standards(30%) + Optimization(25%) + Quality(35%) + Tests(10%)

Range: 0-100 points
```

### Score Levels

| Score | Level | Status | Action |
|-------|-------|--------|--------|
| 85-100 | 🟢 Excellent | Excellent | Continue testing |
| 70-84 | 🟡 Good | Good | Ask user |
| 50-69 | 🟠 Fair | Fair | Recommend optimization |
| 0-49 | 🔴 Poor | Poor | Strongly recommend optimization |

## Review Dimensions

### 1. Standards Compliance (30 points)
- Code standards check
- Naming conventions
- Formatting standards
- Best practices

### 2. Optimization Potential (25 points)
- Performance optimization opportunities
- Algorithm complexity
- Data structure selection
- Caching strategies

### 3. Code Quality (35 points)
- Functional completeness
- Maintainability
- Security
- Error handling

### 4. Test Coverage (10 points)
- Unit tests
- Integration tests
- Edge case tests
- Documentation completeness

## Configuration Options

### Review Modes

```yaml
# Strict mode (high requirements)
strict:
  thresholds:
    critical: 70
    requiresOptimization: 85
    excellent: 95
  maxOptimizationRounds: 5

# Standard mode (recommended)
standard:
  thresholds:
    critical: 50
    requiresOptimization: 70
    excellent: 85
  maxOptimizationRounds: 3

# Lenient mode (fast)
lenient:
  thresholds:
    critical: 40
    requiresOptimization: 60
    excellent: 75
  maxOptimizationRounds: 1
```

### Remediation Categories

```yaml
remediation:
  safeHandoffToCodeOptimizer: true
  categories:
    - formatting      # formatting cleanup
    - imports         # import organization
    - deadCode        # dead code removal
    - simpleRefactors # behavior-preserving cleanup
```

## Output Formats

### Concise Output (Default)

```
📊 Code Review Summary

  Overall Score: 78/100 (Good Quality)

  ✅ All key checks passed
  ✅ 0 critical issues

  Recommendation: Continue testing
```

### Detailed Output

```
📊 Code Review Summary

  Overall Score: 78/100 (Good Quality)

  Component Scores:
    • Standards Compliance: 25/30
    • Optimization Potential: 20/25
    • Code Quality: 28/35
    • Test Coverage: 5/10

  Issues Found:
    • Critical: 0
    • High: 2
    • Medium: 3

  Strengths:
    ✓ Clear code structure
    ✓ Consistent naming
    ✓ Complete error handling

  Weaknesses:
    ✗ Some functions too long (>50 lines)
    ✗ Missing type annotations
    ✗ Unused imports

  Recommendations:
    • Extract long functions into sub-functions
    • Add complete type annotations
    • Clean up unused imports

  Optimization Plan:
    • Safe handoff to code-optimizer: 2 issues
    • Manual fixes: 3 issues
    • Estimated effort: 10 minutes
```

## Usage Examples

### Example 1: Review Single File

```
Please review the code quality of src/gateway.ts file
```

### Example 2: Review Multiple Files

```
Please review the code quality of the following files:
- src/gateway.ts
- src/router.ts
- src/auth.ts
- src/session.ts
```

### Example 3: Review Code Snippet

```
Please review the quality of this code:

\`\`\`typescript
async function processRequest(req: Request) {
  const user = await getUser(req.userId);
  if (!user) {
    throw new Error('User not found');
  }
  const data = await fetchData(user.id);
  return transform(data);
}
\`\`\`

Conduct comprehensive code quality analysis
```

### Example 4: Strict Mode Review

```
Please review code using strict mode:

src/payment.ts

Requirements:
- Must pass all checks
- Report any issues
- Provide detailed optimization recommendations
```

### Example 5: Quick Check

```
Quick check of this code:
[code]

Only report critical issues, no detailed analysis needed
```

### Example 6: Complete Workflow (Review → Optimization)

This example shows the complete workflow from code review to optimization:

**Step 1: User requests code review**
```
Please review the code quality of my project
```

**Step 2: Code review workflow executes and generates report**
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 Code Review Summary
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  Overall Score: 65/100
  Status: 🟠 Fair - Optimization Required

  Issues Found:
    • Critical: 1
    • High: 3
    • Medium: 5

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Next Steps

Score: 65/100 requires optimization.

Optimization is recommended.
```

**Step 3: Recommend code-optimizer**
```
/skill code-optimizer
```

**Step 4: If used, code-optimizer can continue the optimization workflow**
```
🔍 Checking for existing tasks...
📝 No active task found for skill 'code-optimizer'
📄 Creating new task: co_20260323_001.md

Starting code optimization...
```

## Best Practices

### When to Use Review

✅ **Recommended**:
- Before code submission
- After refactoring completion
- Important feature development
- Before code review

❌ **Can Skip**:
- Test code
- Prototype code
- Documentation changes
- Simple formatting adjustments

### Review Frequency Recommendations

- **Large refactoring**: After each phase completion
- **Feature development**: After feature completion
- **Bug fixing**: After fix completion
- **Daily development**: Daily or before each commit

### Integration with Other Tools

This workflow can be combined with:
- Git hooks (pre-commit)
- CI/CD pipelines
- Code review platforms (GitHub PR, GitLab MR)
- IDE plugins

## Technical Details

### Supported Languages

- TypeScript / JavaScript
- Python
- Java
- Go
- C / C++
- Rust
- Shell
- YAML / JSON

### Performance Considerations

| Code Size | File Count | Estimated Time |
|------------|------------|---------------|
| Small | 1-5 | 30s - 1 min |
| Medium | 5-20 | 1-2 min |
| Large | 20+ | 2-5 min |

### Limitations

- Code must be accessible (file path or code snippet)
- Large projects may require more time
- Some language support may be limited
- Depends on code context completeness

## Troubleshooting

### Issue 1: Review Failure

**Possible Causes**:
- Code inaccessible
- Incorrect file path
- Language not supported

**Solutions**:
- Check if file path is correct
- Confirm programming language is supported
- Provide code snippet instead of file path

### Issue 2: Inaccurate Scoring

**Possible Causes**:
- Missing context
- Incomplete code
- Inappropriate configuration

**Solutions**:
- Provide complete code context
- Adjust review mode (strict/standard/lenient)
- Add more related files

### Issue 3: Recommendations Not Applicable

**Possible Causes**:
- Project-specific standards
- Business logic constraints
- Architectural constraints

**Solutions**:
- Adjust recommendations based on project situation
- Consider actual business requirements
- Weigh recommendation feasibility

## Related Skills Integration

### Related Skill Recommendation

This skill can recommend other skills based on review results:

| Review Score | Action | Skill Command |
|--------------|--------|---------------|
| 0-69 | Recommend optimization | `/skill code-optimizer` |
| 70-84 | Ask user, then optimize if yes | `/skill code-optimizer` |
| 85-100 | Complete - no optimization needed | - |

### How to Call Code Optimizer

When optimization is needed, use this exact format:

```
Score: XX/100 requires optimization.

Recommended next step: /skill code-optimizer
```

Then suggest invoking the skill to continue the workflow.

### Related Skills

- **code-standards-checker**: Detailed standards compliance checking when standards concerns dominate the review
- **code-optimizer**: In-depth code optimization guide

## Advanced Usage

### Git Integration

```bash
# Pre-commit hook
git diff --cached --name-only | xargs code-review-workflow

# Check recent modifications
git diff HEAD~1 --name-only | xargs code-review-workflow
```

### CI/CD Integration

```yaml
# GitHub Actions
- name: Code Review
  run: |
    npx code-review-workflow src/
```

### Batch Review

```bash
# Review entire project
code-review-workflow --mode standard src/

# Review specific directory
code-review-workflow --mode strict src/core/
```

## Changelog

### v1.0.0 (2026-03-20)
- Initial version
- Multi-language code review support
- Intelligent scoring system
- Automatic optimization recommendations
- User-friendly interaction

---

**Use this skill for code review to ensure code quality meets standards!**
