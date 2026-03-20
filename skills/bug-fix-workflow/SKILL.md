# Bug Fix Workflow Guide

Guides developers through the complete bug fixing process, from issue discovery to deployment verification, ensuring systematic problem resolution.

## Use Cases

- Bug discovered and needs fixing
- Production environment emergency handling
- Need systematic troubleshooting and fixing
- Need to track bug fixing progress

## Usage

### Method 1: Start Bug Fix Workflow

```
I found a bug: [describe bug symptoms]

Environment info:
- Version: [version number]
- Error logs: [paste error logs]
- Reproduction steps: [describe how to reproduce]
```

### Method 2: Specific Phase Guidance

```
I'm at the [phase name] phase of bug fixing and encountered a problem:
[describe specific problem]

Current situation:
[provide context information]
```

### Method 3: Root Cause Analysis

```
Please help me analyze the root cause of this bug:

Problem symptoms: [description]
Error message: [paste]
Related code: [paste code]
```

## Bug Fix Workflow

This skill guides you through the following 5 phases:

### Phase 1: Issue Discovery & Reproduction 🔍

**Goal**: Collect complete information and reliably reproduce the issue

**Outputs**:
- Issue classification (P0/P1/P2)
- Reproduction script
- Impact assessment

**Key Checks**:
- [ ] Collect error logs/stack traces
- [ ] Record environment info (version, configuration)
- [ ] Clarify actual behavior vs expected behavior
- [ ] Create minimal reproduction path
- [ ] Assess urgency level

### Phase 2: Root Cause Diagnosis 🧐

**Goal**: Find the root cause of the problem

**Outputs**:
- 5 Whys analysis results
- Root cause description
- Issue location (specific code location)

**Key Checks**:
- [ ] Locate specific code position
- [ ] Use 5 Whys to analyze root cause
- [ ] Confirm it's not just surface symptoms
- [ ] Understand issue trigger conditions

**Recommended Tools**:
- Python: pdb, ipdb, logging
- C: gdb, valgrind, AddressSanitizer
- JavaScript/Node.js: Chrome DevTools, ndb
- Go: pprof, delve, race detector
- Java: JDB, VisualVM, YourKit
- Shell: bash -x, set -x, shellcheck

### Phase 3: Solution Design 📋

**Goal**: Design minimal, safe fix solution

**Outputs**:
- Fix solution document
- Impact analysis
- Test plan
- Rollback plan

**Key Checks**:
- [ ] Follow minimal change principle
- [ ] Assess impact scope
- [ ] Identify potential risks
- [ ] Design regression tests
- [ ] Prepare rollback plan

**Solution Template**:
```markdown
## Bug Fix Solution

**Issue Description**:
- Bug: [brief description]
- Root cause: [5 Whys analysis results]

**Fix Solution**:
1. [specific change point 1]
2. [specific change point 2]

**Impact Scope**:
- Modified files: [file list]
- Affected modules: [module list]

**Risk Points**:
- [risk 1] - [mitigation measure]

**Test Plan**:
- [ ] Unit tests
- [ ] Integration tests
- [ ] Regression tests
```

### Phase 4: Fix Implementation 🔧

**Goal**: Implement fix and verify

**Outputs**:
- Fixed code
- New test cases
- Local verification results

**Key Checks**:
- [ ] Create bugfix branch
- [ ] Write tests first (TDD)
- [ ] Implement fix
- [ ] Run complete test suite
- [ ] Test coverage not reduced
- [ ] Code meets standards

**Development Workflow**:
```bash
# 1. Create branch
git checkout -b bugfix/issue-description-1234

# 2. Implement fix (TDD approach)
# Write tests first, ensure they fail
pytest tests/test_fix.py -v  # should fail

# 3. Implement fix code
# [write fix code...]

# 4. Run complete test suite
pytest tests/ -v --cov=. --cov-fail-under=80

# 5. Code quality check
black . --check
flake8 .
mypy .

# 6. Manual fix verification
# - Reproduce original issue, confirm fixed
# - Test edge cases
# - Run related function tests

# ⚠️ Important: Don't commit immediately!
# Ensure all tests pass before considering commit
```

**Test Verification Process**:
```markdown
## Post-Fix Verification Process

### 1. Automated Testing
```bash
# Run unit tests
pytest tests/ -v

# Run integration tests
pytest tests/integration/ -v

# Check test coverage
pytest --cov=. --cov-report=term-missing
```

### 2. Manual Verification
- [ ] Original issue fixed
- [ ] Edge case tests pass
- [ ] Related functions unaffected
- [ ] No significant performance degradation

### 3. Code Review
```bash
# View changes
git diff

# View staged changes
git diff --staged
```

### 4. Pre-commit Confirmation
```bash
# Confirm modified files
git status

# Confirm all tests pass
pytest tests/ -v

# ✅ After all tests pass, ask user
"All tests passed, fix code is ready.
Do you want me to create a commit, or would you like to review it yourself first?"
```

### Phase 5: Verification & Deployment ✅

**Goal**: Ensure fix is effective with no side effects

**Outputs**:
- Verification report
- Deployment checklist
- Monitoring metrics

**Key Checks**:
- [ ] Issue symptoms resolved
- [ ] Edge case tests pass
- [ ] Regression tests pass
- [ ] No performance degradation
- [ ] Documentation updated
- [ ] Code review approved

**Verification Checklist**:
```markdown
## Bug Fix Verification Checklist

**Functional Verification**:
- [ ] Issue symptoms resolved
- [ ] Expected behavior works correctly
- [ ] Edge case tests pass
- [ ] Regression tests pass

**Performance Verification** (if applicable):
- [ ] Performance tests pass
- [ ] No performance degradation

**Code Quality**:
- [ ] Code meets standards
- [ ] No new warnings
- [ ] Test coverage adequate
- [ ] Code review approved

**Documentation Updates**:
- [ ] CHANGELOG updated
- [ ] Related documentation synced
```

## Issue Classification & Response

| Type | Priority | Branch | Response Time |
|------|----------|--------|---------------|
| Crash/coredump | 🔴 P0 | hotfix/ | Within 1 hour |
| Data loss | 🔴 P0 | hotfix/ | Within 1 hour |
| Complete function failure | 🔴 P0 | hotfix/ | Within 4 hours |
| Severe performance degradation | 🟡 P1 | bugfix/ | Within 1 day |
| Intermittent errors | 🟡 P1 | bugfix/ | Within 1 week |
| UI issues | 🟢 P2 | bugfix/ | Within 2 weeks |

## Root Cause Analysis Techniques

### 5 Whys Analysis

```
Issue: [symptom]

Why 1: Why?
  → [reason 1]

Why 2: Why?
  → [reason 2]

Why 3: Why?
  → [reason 3]

Why 4: Why?
  → [reason 4]

Why 5: Why?
  → [root cause]
```

### Common Pitfalls to Avoid

| Pitfall | Problem | Solution |
|---------|---------|----------|
| Only fix symptoms | Root cause not addressed | Use 5 Whys analysis |
| Introduce new bugs | Insufficient regression testing | Run complete test suite |
| Ignore edge cases | Edge case failures | Test boundary values, null, empty |
| Insufficient logging | Difficult to debug | Add key path logging |
| Performance degradation | Fix becomes slower | Run performance tests |

## Debugging Tools Guide

### Python
```bash
# pdb breakpoint debugging
python -m pdb app.py
import pdb; pdb.set_trace()

# ipdb enhanced version
pip install ipdb
export PYTHONBREAKPOINT=ipdb.set_trace

# pytest debugging
pytest tests/test_app.py -v -s --pdb
```

### C Language
```bash
# gdb debugging
gdb --args ./myapp --verbose
(gdb) run
(gdb) bt
(gdb) print variable

# valgrind memory detection
valgrind --leak-check=full ./myapp

# AddressSanitizer
gcc -fsanitize=address -g myapp.c
./a.out
```

### Node.js
```bash
# Chrome DevTools
node --inspect-brk app.js

# ndb improved version
npm install -g ndb
ndb app.js
```

## Example Conversations

### Starting Bug Fix

**User**:
```
I found a bug: User gets 500 error after login

Environment info:
- Version: v1.2.0
- Error log: AttributeError: 'NoneType' object has no attribute 'id'
- Reproduction steps: New user logs in immediately after registration
```

**Assistant**:
```
## Phase 1: Issue Discovery & Reproduction

**Issue Classification**: 🟡 P1 - Function affected but workaround exists

**Next Steps**:
1. Provide complete error stack trace
2. Confirm if issue can be reliably reproduced
3. Check related code

Please provide:
- Complete error stack trace
- Related code snippets (user login logic)
- Database query logs (if any)

I will help you locate the issue and develop a fix plan.
```

### Root Cause Analysis

**User**:
```
Please analyze root cause:

Error message:
Traceback (most recent call last):
  File "app.py", line 123, in login
    user = User.query.get(user_id)
AttributeError: 'NoneType' object has no attribute 'id'

Related code:
def login(user_id):
    user = User.query.get(user_id)
    return user.id
```

**Assistant**:
```
## Phase 2: Root Cause Diagnosis

**5 Whys Analysis**:

Why 1: Why AttributeError?
  → user object is None

Why 2: Why is user None?
  → User.query.get() returns None (user doesn't exist)

Why 3: Why doesn't user exist?
  → New user registration may not have written to database yet
  → Or user_id is incorrect

Why 4: Why no check?
  → Code assumes user always exists

Why 5: Why no assumption?
  → Missing null check

**Root Cause**: Missing null check, assumes user always exists

**Location**: app.py line 123

**Fix Solution**:
```python
def login(user_id):
    user = User.query.get(user_id)
    if not user:
        raise ValueError(f"User {user_id} not found")
    return user.id
```

Would you like me to help implement the fix?
```

## Progress Tracking

When using this skill, automatically tracks:
- Current phase
- Completed check items
- Pending tasks
- Blocking issues

## Emergency Bug Fast Track

For P0 critical bugs, use **Emergency Mode**:

```
Emergency Bug: [description]

Symptoms:
- [affected scope]
- [business impact]

Needs:
- Immediate rollback?
- Emergency patch?
- Temporary workaround?
```

Emergency mode will:
- Skip non-essential steps
- Prioritize service recovery
- Provide temporary solutions
- Complete fix afterward

## Common Bug Pattern Recognition

### Null Pointer/None Reference
```python
# Symptoms
AttributeError: 'NoneType' object has no attribute 'xxx'

# Common causes
- Database query returns None
- Configuration not set
- Function returns None without check

# Fix solution
def get_user(user_id: int) -> User:
    user = db.query.get(user_id)
    if not user:
        raise ValueError(f"User {user_id} not found")
    return user
```

### Race Conditions
```python
# Symptoms
- Data inconsistency
- Intermittent errors
- Data corruption

# Common causes
- Multi-thread/process concurrent access
- Missing lock protection
- Time-of-check to time-of-use (TOCTOU)

# Fix solution
import threading

lock = threading.Lock()

def update_user(user_id: int, data: dict):
    with lock:
        user = db.query.get(user_id)
        user.update(data)
        db.commit()
```

### Memory Leaks
```c
// Symptoms
- Memory usage continuously growing
- Program becomes slower
- OOM killed

// Common causes
- malloc without free
- Circular references
- Unreleased resources

// Fix solution
void process() {
    char *buffer = malloc(size);
    if (buffer) {
        // processing
        free(buffer);  // ensure release
        buffer = NULL;
    }
}
```

### Performance Degradation
```python
# Symptoms
- Response time increases
- CPU usage 100%
- Slow database queries

# Common causes
- N+1 queries
- Missing indexes
- High algorithmic complexity
- Cache invalidation

# Fix solution
# Use indexes
CREATE INDEX idx_user_id ON orders(user_id);

# Use cache
from functools import lru_cache

@lru_cache(maxsize=1000)
def get_user(user_id: int):
    return db.query.get(user_id)
```

## Log Analysis Techniques

### Quick Error Location
```bash
# Python application logs
tail -f app.log | grep ERROR
grep "ERROR" app.log | tail -100

# Find specific time period
grep "2024-03-19 10:" app.log

# Find specific user
grep "user_id=123" app.log

# Count error types
grep "ERROR" app.log | awk -F':' '{print $3}' | sort | uniq -c
```

### System Resource Monitoring
```bash
# CPU usage
top -p $(pidof myapp)

# Memory usage
ps aux | grep myapp
pmap $(pidof myapp)

# Network connections
netstat -anp | grep $(pidof myapp)
lsof -p $(pidof myapp) -i

# File descriptors
lsof -p $(pidof myapp) | wc -l
```

### Database Performance Analysis
```sql
-- Slow query log
SELECT * FROM pg_stat_statements
ORDER BY mean_exec_time DESC
LIMIT 10;

-- Lock waiting
SELECT * FROM pg_stat_activity
WHERE state != 'idle';

-- Table size
SELECT
    schemaname,
    tablename,
    pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename))
FROM pg_tables
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;
```

## Environment Isolation

### Docker Container Debugging
```bash
# Enter container
docker exec -it container_name /bin/bash

# View logs
docker logs container_name --tail 100

# Copy file to container
docker cp local_file container_name:/path/

# Copy file from container
docker cp container_name:/path/file local_file
```

### Python Virtual Environment
```bash
# Create isolated environment
python -m venv debug_env
source debug_env/bin/activate

# Install debug version
pip install -e .

# Run debugging
python -m pdb app.py
```

### Minimal Reproduction Environment
```python
# Create independent reproduction script
cat > reproduce_bug.py << 'EOF'
import sys
sys.path.insert(0, '/path/to/module')

from myapp import process
from test_data import SAMPLE_DATA

result = process(SAMPLE_DATA)
print(f"Result: {result}")
EOF

python reproduce_bug.py
```

## Performance Issue Diagnosis

### Python Profiling
```bash
# Use cProfile
python -m cProfile -o profile.stats myapp.py
python -m pstats profile.stats

# Use memory_profiler
pip install memory_profiler
python -m memory_profiler myapp.py

# Use line_profiler
pip install line_profiler
kernprof -l -v myapp.py
```

### Database Performance Analysis
```sql
-- Analyze query plan
EXPLAIN ANALYZE SELECT * FROM users WHERE id = 123;

-- Check index usage
SELECT * FROM pg_stat_user_tables;

-- View table statistics
ANALYZE TABLE users;
```

### Network Issue Diagnosis
```bash
# Test connection
curl -v http://localhost:8080/health

# Check DNS
nslookup api.example.com

# Trace route
traceroute api.example.com

# Test port
telnet localhost 8080
nc -zv localhost 8080
```

## Rollback Decision Guide

### When to Rollback
```
Consider rollback when:
✅ Service completely unavailable
✅ Data corruption or loss
✅ Severe performance degradation (>50% impact)
✅ Security vulnerability exploited
✅ Critical business process interrupted

Can observe when:
⏸️ Error rate slightly increases (<1%)
⏸️ Non-critical function abnormalities
⏸️ Slight performance decline (<10%)
```

### Rollback Steps
```bash
# 1. Quick assessment
# Check monitoring metrics
# Confirm issue scope

# 2. Execute rollback
git revert <commit-hash>
# or
git checkout <previous-tag>

# 3. Emergency deployment
# Use automated deployment tools
# Or manual deployment

# 4. Verification
# Check service recovery
# Monitor metrics normal

# 5. Post-incident analysis
# Write incident report
# Develop prevention measures
```
