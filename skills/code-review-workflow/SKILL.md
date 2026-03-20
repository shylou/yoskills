# Code Review Workflow

Automated code review workflow that conducts comprehensive code quality checks, scoring, and optimization recommendations after code modifications.

## ⚠️ EXECUTION REQUIREMENTS

When this skill is invoked, you MUST follow this complete workflow:

1. **Perform code review** and generate score (0-100)
2. **Make intelligent decision** based on score (see "Intelligent Decision" section below)
3. **Execute the decision** - either call code-optimizer or ask user
4. **NEVER end without taking action** - always proceed to next step

**Do NOT just report findings and stop.** The workflow must continue to optimization if needed.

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

### 3. Intelligent Decision (CRITICAL - Must Execute)

After generating the review report, **you must take action based on the score**:

| Score Range | Action | Command to Execute |
|-------------|--------|-------------------|
| 0-49 | 🔴 **Auto-optimize** | Immediately call `/skill code-optimizer` |
| 50-69 | 🟠 **Auto-optimize** | Immediately call `/skill code-optimizer` |
| 70-84 | 🟡 **Ask user** | "Score is XX/100. Run optimization? (y/n)" |
| 85-100 | 🟢 **Continue testing** | "Code quality excellent. Ready for testing." |

**Important**: This decision step is **mandatory**. Always conclude your review with the appropriate action.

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

### For 0-69 points (🔴🟠 Auto-optimize):
Score: XX/100 requires optimization.

Starting automatic optimization...
[Execute: /skill code-optimizer]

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
| 50-69 | 🟠 Fair | Fair | Auto-optimize |
| 0-49 | 🔴 Poor | Poor | Auto-optimize |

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

### Auto-fix Options

```yaml
autoFix:
  enabled: true
  categories:
    - formatting      # formatting
    - imports         # import organization
    - deadCode        # dead code removal
    - simpleRefactors # simple refactoring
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
    • Auto-fixable: 2 issues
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

Starting automatic optimization...
```

**Step 3: Automatically call code-optimizer**
```
/skill code-optimizer
```

**Step 4: Code-optimizer creates task file and executes optimization**
```
🔍 Checking for existing tasks...
📝 No existing task found for project 'myproject'
📄 Creating new task: co_myproject_main_20260320.md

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

### Automatic Skill Chaining

This skill automatically chains to other skills based on review results:

| Review Score | Action | Skill Command |
|--------------|--------|---------------|
| 0-69 | Auto-optimize | `/skill code-optimizer` |
| 70-84 | Ask user, then optimize if yes | `/skill code-optimizer` |
| 85-100 | Complete - no optimization needed | - |

### How to Call Code Optimizer

When optimization is needed, use this exact format:

```
Score: XX/100 requires optimization.

Calling /skill code-optimizer...
```

Then invoke the skill to continue the workflow.

### Related Skills

- **code-standards-checker**: Detailed standards compliance checking
- **code-optimizer**: In-depth code optimization guide (auto-called after review)
- **code-review-assistant**: Comprehensive code review assistant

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
