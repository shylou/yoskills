---
name: feature-dev-workflow
description: End-to-end feature development workflow. Use when a user needs structured help from requirements and design through implementation, testing, review, and deployment.
---

# Feature Development Workflow Guide

Guides developers through the complete feature implementation process, from requirement understanding to deployment monitoring, ensuring systematic delivery of high-quality features.

## First Response Contract

Your first response after loading this skill must initialize workflow state before any design or edits.

- Do not propose implementation steps yet.
- Do not edit files yet.
- Do not start technical design in depth yet.
- First resolve the helper path, run `project-scan.sh`, run `task-tracker.sh resume ...`, and if resuming an existing task, run `render-task-summary.sh`.
- Only after those commands succeed may you design, plan, or modify code.

## Use Cases

- Developing new features
- Implementing product requirements
- Refactoring existing modules
- Repaying technical debt
- Need systematic development workflow

## Usage

### Method 1: Start Feature Implementation

```
I need to implement a feature: [describe feature requirements]

Requirements details:
- Feature goal: [what problem to solve]
- User scenarios: [who uses it, how to use it]
- Acceptance criteria: [how to determine completion]
```

### Method 2: Phase-Specific Guidance

```
I'm at the [phase name] phase of feature implementation and need help:

Current situation:
[describe current status and problems encountered]
```

### Method 3: Technical Design Review

```
Please review my technical design:

Feature description: [brief description]
Technical solution: [solution description]
Architecture design: [architecture description]

Need review on:
- Architecture rationality
- Technology selection
- Potential risks
- Improvement suggestions
```

### Method 4: Effort Estimation

```
Please help me estimate the effort for this feature:

Feature requirements: [detailed requirements]
Tech stack: [Python/C/JavaScript, etc.]
Complexity: [simple/medium/complex]
```

## Required Startup Workflow

Before making any code changes, you MUST complete these steps in order.

1. Resolve the helper path.
   - Prefer `$HOME/.claude/skills/.yoskills/scripts/` when it exists.
   - Otherwise use `$HOME/.codex/skills/.yoskills/scripts/` when it exists.
   - Only when working inside the `yoskills` repository itself, use `./scripts/`.
2. Run `project-scan.sh --format json` with the resolved helper path.
3. Run `task-tracker.sh resume feature-dev-workflow "<feature summary>"` with the resolved helper path.
4. If the task already existed, run `render-task-summary.sh feature-dev-workflow --format markdown` with the resolved helper path.
5. Only after task tracking is initialized may you design, inspect, or edit code.

Never start editing files immediately after loading this skill.
If you skipped any startup step, stop and run it first.

## Required Runtime Behavior

- Treat task tracking as mandatory workflow state, not optional guidance.
- Use `task-tracker.sh current feature-dev-workflow` when you need a quick state check.
- After each major milestone, run:
  `task-tracker.sh note feature-dev-workflow "<progress note>" --phase "<current phase>" --next "<next action>"`
- If work cannot continue, run one of:
  - `task-tracker.sh pause feature-dev-workflow "<reason>"`
  - `task-tracker.sh block feature-dev-workflow "<reason>"`
  - `task-tracker.sh cancel feature-dev-workflow "<reason>"`
- When the feature is complete and verified, run:
  `task-tracker.sh complete feature-dev-workflow "<completion note>"`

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
- New or expanded functionality should normally include corresponding tests.
- If tests are not added, explain why the change can safely proceed without them.
- Evaluate whether docs, config examples, changelog notes, migration notes, or rollout guidance also need updates.
- Keep implementation aligned with the approved scope and avoid unrequested functional expansion.
- Run the smallest relevant verification steps before concluding the task, and explicitly state what could not be verified.

## Feature Implementation Workflow

This skill guides you through the following 7 phases:

### Phase 1: Requirements Understanding 📝

**Goal**: Clarify requirements, avoid misunderstandings and rework

**Key Questions**:
- What is the specific functionality?
- What problem does it solve?
- What are the success criteria?
- What are the boundary conditions? (what NOT to do)
- What are performance requirements? (response time, throughput)
- What are compatibility requirements? (backward compatibility, browser support)

**Outputs**:
- Requirements clarification document
- Acceptance criteria
- Boundary conditions list

**Checklist**:
- [ ] Confirm requirements with product/user
- [ ] Clarify business value
- [ ] Define acceptance criteria
- [ ] Identify boundary conditions
- [ ] Specify performance requirements
- [ ] Evaluate compatibility

### Phase 2: Technical Design 🏗️

**Goal**: Design implementable technical solution

**Design Content**:
1. **Architecture Design**
   - System architecture diagram
   - Module division
   - Interface definitions

2. **Data Design**
   - Data structures
   - Database schema
   - API interfaces

3. **Security Design**
   - Authentication and authorization
   - Data protection
   - Security measures

4. **Performance Design**
   - Performance targets
   - Optimization strategies
   - Caching solutions

**Outputs**:
- Technical design document
- Architecture diagrams/flowcharts
- Interface definitions

**Checklist**:
- [ ] Complete technical design document
- [ ] Draw architecture diagrams
- [ ] Define interfaces
- [ ] Assess technical risks
- [ ] Consider performance optimization
- [ ] Consider security measures

### Phase 3: Implementation Plan 📋

**Goal**: Break down tasks, estimate effort

**WBS Task Breakdown**:
| Task | Estimate | Dependencies | Risk | Mitigation |
|------|----------|--------------|------|-----------|
| Data model | 0.5 day | None | Low | Reference similar features |
| Interface implementation | 1 day | Data model | Medium | Technical research |
| Core logic | 2 days | Interface | Medium | Unit testing |
| Testing | 1 day | Core logic | Low | Test framework |
| Documentation | 0.5 day | Core logic | Low | Documentation template |
| **Total** | **5 days** | - | - | **With buffer = 6 days** |

**Outputs**:
- Task breakdown list
- Time estimates
- Milestone definitions

**Checklist**:
- [ ] Complete task breakdown
- [ ] Reasonable effort estimates
- [ ] Consider dependencies
- [ ] Identify risk points
- [ ] Reserve buffer time

### Phase 4: Coding Implementation 💻

**Goal**: High-quality feature implementation

**Development Workflow**:
```bash
# 1. Create feature branch
git checkout -b feature/new-feature-1234

# 2. Incremental development (TDD approach)
# Write tests first
# Write test cases, ensure tests fail

# Implement functionality
# Write feature code

# Run tests
pytest tests/ -v

# 3. Code quality checks
black .
flake8 .
mypy .

# ⚠️ Important: Test before every commit
# Don't accumulate too much untested code

# 4. Incremental commits (after tests pass)
# git commit -m "feat(module): add basic structure (WIP)"
# git commit -m "feat(module): implement core logic"
# git commit -m "test(module): add unit tests"
```

**Test Verification Workflow**:
```
## Post-Code Change Verification Process

### 1. Automated Testing
# bash
# Unit tests
pytest tests/ -v

# Integration tests
pytest tests/integration/ -v

# Test coverage
pytest --cov=. --cov-report=term-missing --cov-fail-under=80

### 2. Code Quality Checks
# bash
# Code formatting
black .

# Lint checking
flake8 . --max-line-length=100

# Type checking
mypy .

### 3. Manual Function Verification
- [ ] Core functionality works correctly
- [ ] Boundary condition tests pass
- [ ] Error handling is correct
- [ ] Performance meets requirements

### 4. Pre-commit Confirmation
# bash
# View changes
git diff

# Confirm tests pass
pytest tests/ -v

# ✅ After all tests pass, ask user
"Feature implemented, all tests passed.
 View changes: git diff
 Do you want to commit, or would you like to continue refining?"
```

**Outputs**:
- Implemented feature code
- Unit tests
- Technical documentation

**Checklist**:
- [ ] Follow code standards
- [ ] Write unit tests
- [ ] Local tests pass
- [ ] Self-code review complete
- [ ] Update technical documentation

### Phase 5: Testing Verification ✅

**Goal**: Ensure functionality correctness and quality

**Test Pyramid**:
```
     /\
    /  \     E2E tests (3-5 key scenarios)
   /____\
  /      \   Integration tests (15-20 API tests)
 /________\
/          \ Unit tests (80%+ coverage)
```

**Test Requirements**:
- Unit test coverage ≥ 80%
- Integration tests for critical paths
- E2E tests for main scenarios
- Performance tests (if performance involved)
- Security tests (if security involved)

**Outputs**:
- Test report
- Coverage report
- Performance test results

**Checklist**:
- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] E2E tests pass
- [ ] Test coverage meets requirements
- [ ] Performance tests pass (if needed)
- [ ] Manual tests pass

### Phase 6: Review and Merge 👀

**Goal**: Pass code review, merge code

**PR Preparation**:
```markdown
### Pull Request

#### Change Summary
[briefly describe implemented functionality]

### Change Type
- [x] New feature

### Testing
- [x] Unit tests added
- [x] Integration tests added
- [x] Manual tests pass
- [x] Performance tests pass (if needed)

### Documentation
- [x] API documentation updated
- [x] README updated
- [x] CHANGELOG updated

### Review Points
1. Is architecture design reasonable
2. Does code quality meet standards
3. Is test coverage sufficient
4. Is performance acceptable
5. Are there security vulnerabilities
```

**Outputs**:
- PR description document
- Code review comments
- Modified code

**Checklist**:
- [ ] Complete PR description
- [ ] Code review approved
- [ ] Review comments addressed
- [ ] CI checks pass
- [ ] Conflicts resolved

### Phase 7: Deployment and Monitoring 🚀

**Goal**: Safe deployment, monitor operations

**Pre-deployment Checklist**:
```markdown
### Deployment Checklist

- [ ] Code merged to main branch
- [ ] CI/CD checks pass
- [ ] Test environment verification passes
- [ ] Performance benchmark tests pass
- [ ] Monitoring metrics configured
- [ ] Rollback plan prepared
- [ ] Release notes prepared
```

**Monitoring Metrics**:
- Error rate: target < 0.1%
- Response time: P95 < 500ms
- Resource usage: CPU < 70%, Memory < 80%
- Business metrics: defined per business

**Outputs**:
- Deployment report
- Monitoring dashboard
- Operational status summary

**Checklist**:
- [ ] Deployment successful
- [ ] Monitoring normal
- [ ] Error rate normal
- [ ] Performance normal
- [ ] User feedback positive
- [ ] Rollback plan prepared

## Common Pitfalls to Avoid

### Requirements Understanding Pitfalls

| Pitfall | Problem | Solution |
|---------|---------|----------|
| Unclear requirements | Rework and redo | Sufficient communication, confirm acceptance criteria |
| Scope creep | Schedule delays | Clear boundaries, control scope |
| Ignoring boundary conditions | Quality issues | Clarify what NOT to do |

### Technical Design Pitfalls

| Pitfall | Problem | Solution |
|---------|---------|----------|
| Over-design | High complexity | YAGNI principle |
| Ignoring scalability | Hard to maintain | Reserve extension points |
| Ignoring performance | Poor performance | Performance testing + monitoring |

### Development Implementation Pitfalls

| Pitfall | Problem | Solution |
|---------|---------|----------|
| Underestimating complexity | Schedule delays | Sufficient research + 30% buffer |
| Ignoring testing | Poor quality | TDD or parallel testing |
| Missing documentation | Hard to maintain | Write documentation in parallel |
| Accumulating technical debt | Difficult maintenance | Regularly repay debt |

## Effort Estimation Guide

### Complexity Assessment

**Simple Features** (1-3 days):
- CRUD operations
- Simple forms
- Basic queries

**Medium Features** (3-7 days):
- Multi-table relationships
- Complex business logic
- Requires caching

**Complex Features** (7-14 days):
- Involves multiple systems
- High performance requirements
- Requires refactoring

### Estimation Formula

```
Total Effort = Base Development Time × Complexity Factor × Buffer

Complexity Factor:
- Simple: 1.0
- Medium: 1.3
- Complex: 1.5

Buffer:
- New feature: +30%
- Familiar domain: +20%
- Unfamiliar domain: +50%
```

## Example Conversations

### Starting Feature Implementation

**User**:
```
I need to implement user authentication feature

Requirements details:
- Feature goal: Allow users to login with email and password
- User scenarios: User enters email and password on login page
- Acceptance criteria: Redirect to homepage after successful login
- Performance requirement: Login response time < 500ms
```

**Assistant**:
```
## Phase 1: Requirements Understanding

**Requirements Clarification**:

I need to confirm the following:

1. **Feature Scope**:
   - Is registration functionality needed?
   - Is password reset needed?
   - Is remember me functionality needed?

2. **Security Requirements**:
   - Password complexity requirements?
   - Is CAPTCHA needed?
   - Is two-factor authentication needed?

3. **Technical Requirements**:
   - What technology stack to use?
   - Is there an existing user system?
   - What is the database structure?

4. **Boundary Conditions**:
   - How to handle duplicate registration?
   - How many failed attempts before lockout?
   - How long to keep login session?

Please answer these questions, and I'll help you complete the technical design and implementation plan.
```

### Technical Design Review

**User**:
```
Please review my technical design:

Feature description: User authentication login
Technical solution: Use JWT for authentication
Architecture design:
- Frontend: React + TypeScript
- Backend: Python + FastAPI
- Database: PostgreSQL
```

**Assistant**:
```
## Example: Technical Design Review

### ✅ Pros

1. **Reasonable Tech Stack**
   - FastAPI has good performance, suitable for API development
   - JWT is stateless, suitable for distributed systems
   - PostgreSQL is reliable, supports transactions

2. **Clear Architecture**
   - Frontend-backend separation
   - RESTful API

### ⚠️ Improvement Suggestions

**🔴 Security Issues**

1. **JWT Security**
   - Issue: How to store JWT secret key?
   - Suggestion: Use environment variables, rotate regularly
   - Code:
     ```python
     import os
     SECRET_KEY = os.getenv("JWT_SECRET_KEY")
     if not SECRET_KEY:
         raise ValueError("JWT_SECRET_KEY not set")
     ```

2. **Password Storage**
   - Issue: How to store passwords?
   - Suggestion: Use bcrypt hashing
   - Code:
     ```python
     import bcrypt

     def hash_password(password: str) -> str:
         salt = bcrypt.gensalt()
         return bcrypt.hashpw(password.encode(), salt)
     ```

**🟡 Performance Optimization**

3. **Login State Management**
   - Suggestion: Use Redis cache for JWT blacklist
   - Reason: Support forced logout

4. **Database Optimization**
   - Suggestion: Create index on users table
   - Code:
     ```sql
     CREATE INDEX idx_users_email ON users(email);
     ```

### 📋 Missing Parts

1. **Error Handling**
   - How to handle login failures?
   - How to respond to server errors?

2. **Logging**
   - Login success/failure logs
   - Anomaly login monitoring

3. **Rate Limiting**
   - Prevent brute force attacks
   - Suggestion: Use Redis for rate limiting

### 🎯 Next Steps

1. Improve security design
2. Add error handling
3. Design logging and monitoring
4. Re-enter implementation phase after improvements

Would you like me to help you improve the technical design?
```

## Technical Design Review Framework

### Review Dimension Checklist

**Architecture Rationality**
- [ ] Clear module division, single responsibility
- [ ] Clear interface definitions, reasonable dependencies
- [ ] Sufficient scalability consideration, reserved extension points
- [ ] Clear basis for technology selection

**Security**
- [ ] Complete authentication and authorization mechanisms
- [ ] Sensitive data protection measures
- [ ] Input validation and output encoding
- [ ] Prevent common attacks (SQL injection, XSS, etc.)

**Performance**
- [ ] Clear and measurable performance targets
- [ ] Bottleneck identification and optimization plans
- [ ] Reasonable caching strategies
- [ ] Database query optimization

**Maintainability**
- [ ] Clear code structure
- [ ] Unified naming conventions
- [ ] Complete error handling
- [ ] Sufficient logging

**Testability**
- [ ] Modules easy to unit test
- [ ] Dependencies can be mocked
- [ ] Test data preparation plan
- [ ] Integration testing strategy

### Technical Decision Record Template

```markdown
## [Decision Title] - [Date]

### Context
[Describe background and problem needing decision]

### Considered Options
| Option | Pros | Cons |
|--------|------|------|
| Option A | ... | ... |
| Option B | ... | ... |

### Decision
Selection: [Option A]

### Rationale
1. [Reason 1]
2. [Reason 2]

### Impact
- Positive impact: [describe]
- Negative impact: [describe]
- Risks: [describe and mitigation measures]

### When to Reconsider
[Describe under what circumstances this decision needs re-evaluation]
```

## Incremental Development Strategy

### Iteration Planning

**Round 1: Basic Framework** (20% time)
```python
# Goal: Build basic structure, validate technical feasibility
# Output: Runnable minimal skeleton
class FeatureSkeleton:
    def __init__(self):
        self.config = {}
        self.logger = setup_logger()

    def main_method(self):
        # TODO: Implement core logic
        pass
```

**Round 2: Core Functionality** (50% time)
```python
# Goal: Implement main business logic
# Output: Complete functionality, no tests
class FeatureSkeleton:
    def main_method(self):
        # Core business logic implementation
        result = self.process_data()
        return self.transform(result)
```

**Round 3: Testing Completion** (20% time)
```python
# Goal: Add complete test coverage
# Output: Test coverage ≥ 80%
def test_main_method():
    feature = FeatureSkeleton()
    assert feature.main_method() == expected
```

**Round 4: Optimization and Documentation** (10% time)
```python
# Goal: Performance optimization and documentation completion
# Output: Complete documentation, performance meets targets
```

### Prototype Validation Methods

**Technical Prototype** (1-2 days)
```python
# Validate technical feasibility
def prototype_api_integration():
    """Verify if third-party API is available"""
    try:
        client = APIClient()
        response = client.test_call()
        return response.status == 200
    except Exception as e:
        log.error(f"Prototype validation failed: {e}")
        return False
```

**UI Prototype** (1 day)
```python
# Validate user experience
# Use frontend framework to quickly build interactive prototype
# Collect user feedback before implementing backend
```

## Testing Strategy Detail

### Unit Testing Patterns

**Test Naming Convention**
```python
def test_[method]_[scenario]_[expected]()
    # method_scenario_expected_result

def test_user_login_with_valid_credentials_return_success():
    user = User(email="test@example.com", password="validpass")
    result = user.login()
    assert result.success == True
```

**Test Data Construction**
```python
# ❌ Bad: Hardcoded test data
def test_process():
    data = {"name": "test", "value": 123}
    assert process(data) == "expected"

# ✅ Good: Use factory pattern
@pytest.fixture
def sample_data():
    return DataFactory.create(name="test", value=123)

def test_process(sample_data):
    assert process(sample_data) == "expected"
```

**Boundary Test Template**
```python
class TestFeature:
    def test_normal_case(self):
        """Normal scenario"""
        assert function(normal_input) == expected

    def test_boundary_min(self):
        """Minimum boundary"""
        assert function(min_value) == expected

    def test_boundary_max(self):
        """Maximum boundary"""
        assert function(max_value) == expected

    def test_empty_input(self):
        """Empty input"""
        assert function(empty) == expected

    def test_invalid_input(self):
        """Invalid input"""
        with pytest.raises(ValueError):
            function(invalid)
```

### Integration Testing Strategy

**API Test Template**
```python
def test_api_create_order():
    response = client.post("/api/orders", json={
        "user_id": 1,
        "items": [{"product_id": 1, "quantity": 2}]
    })

    assert response.status_code == 201
    assert response.json()["order_id"] > 0
    assert response.json()["total"] == 200

    # Validate database state
    order = db.query(Order).get(response.json()["order_id"])
    assert order is not None
    assert order.status == "pending"
```

### E2E Test Scenarios

**Key User Journeys**
```python
def test_user_purchase_flow():
    # 1. User registration
    page.goto("/register")
    page.fill("email", "test@example.com")
    page.fill("password", "securepass")
    page.click("button[type=submit]")

    # 2. Browse products
    page.goto("/products")
    page.click("text=Product 1")

    # 3. Add to cart
    page.click("text=Add to Cart")

    # 4. Checkout
    page.goto("/cart")
    page.click("text=Checkout")
    page.fill("card_number", "4111111111111111")
    page.click("text=Pay")

    # 5. Verify order confirmation
    assert page.url == "/order/confirmation"
    assert page.text("content") includes "Order #"
```

## Deployment Best Practices

### Pre-deployment Verification Checklist

**Automated Checks**
```bash
#!/bin/bash
# pre-deploy-check.sh

echo "🔍 Running pre-deployment checks..."

# 1. Code quality checks
echo "▶️ Running linter..."
black . --check
flake8 . --max-line-length=100
mypy .

# 2. Run tests
echo "▶️ Running test suite..."
pytest --cov=. --cov-fail-under=80

# 3. Security scan
echo "▶️ Security scanning..."
bandit -r . --skip B101
safety check

# 4. Dependency check
echo "▶️ Checking dependencies..."
pip-audit

# 5. Version consistency
echo "▶️ Checking version..."
python -c "import myapp; print(myapp.__version__)"

echo "✅ All checks passed"
```

### Rollback Strategy

**Database Migration Rollback**
```python
# migrations/versions/001_add_feature.py
def upgrade():
    op.create_table('new_feature',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('data', sa.String(), nullable=False)
    )

def downgrade():
    # How to handle existing data on rollback?
    # Option 1: Keep data, rename table
    op.rename_table('new_feature', 'new_feature_deprecated')

    # Option 2: Backup data then drop
    op.execute("CREATE TABLE new_feature_backup AS SELECT * FROM new_feature")
    op.drop_table('new_feature')
```

**Feature Toggle Rollback**
```python
# features.py
from functools import lru_cache
import os

@lru_cache()
def is_feature_enabled(feature_name: str) -> bool:
    """Control feature toggle via environment variables"""
    return os.getenv(f"ENABLE_{feature_name.upper()}", "false") == "true"

# usage.py
if is_feature_enabled("new_checkout"):
    render_new_checkout()
else:
    render_legacy_checkout()
```

### Canary Release Strategy

**User ID-based Canary**
```python
def should_use_new_feature(user_id: int) -> bool:
    """Canary strategy based on user ID"""
    # 10% of users use new feature
    return user_id % 10 == 0

# Progressive rollout
# Week 1: user_id % 10 == 0 (10%)
# Week 2: user_id % 5 == 0 (20%)
# Week 3: user_id % 2 == 0 (50%)
# Week 4: All users (100%)
```

**Region-based Canary**
```python
def should_use_new_feature_region(region: str) -> bool:
    """Canary strategy based on region"""
    allowed_regions = {"cn-north-1", "us-west-1"}
    return region in allowed_regions
```

## Progress Tracking Templates

### Daily Progress Report

```markdown
## Feature Development Progress - [Date]

### Completed Today
- [x] Database schema design
- [x] API interface definition
- [x] Basic framework setup

### In Progress
- [ ] Core business logic implementation (60%)
  - Completed: User authentication
  - In progress: Order processing
  - Not started: Payment integration

### Planned for Tomorrow
- Complete order processing logic
- Start payment integration
- Write unit tests

### Blocking Issues
None

### Risk Alert
- Third-party payment API documentation incomplete, may need extra research time

### Updated Time Estimate
- Original estimate: 5 days
- Current estimate: 6 days (+1 day due to payment API complexity)
```

### Milestone Tracking

```markdown
## Milestone Progress

| Milestone | Planned Date | Actual Date | Status | Notes |
|-----------|--------------|-------------|--------|-------|
| M1: Design Complete | Day 2 | Day 2 | ✅ | On time |
| M2: Development Complete | Day 5 | Day 6 | ⚠️ | 1 day delay |
| M3: Testing Complete | Day 6 | Day 7 | ⏳ | Expected 1 day delay |
| M4: Release | Day 7 | Day 8 | ⏳ | Follow-up adjustments |

### Critical Path
```
Design → Development → Testing → Release
  ✅        ⚠️         ⏳        ⏳
```

### Resource Consumption
- Development time: 6/5 days (120%)
- Testing time: 1/1 days (estimated)
- Buffer time: Used 1 day, remaining 0 days
```

## Common Implementation Patterns

### Python Async Processing Pattern

```python
# ❌ Bad: Synchronous blocking
def fetch_multiple_users(user_ids: list[int]) -> list[User]:
    users = []
    for user_id in user_ids:
        user = db.query(User).get(user_id)  # Blocking
        users.append(user)
    return users

# ✅ Good: Async concurrent
import asyncio

async def fetch_multiple_users(user_ids: list[int]) -> list[User]:
    async def fetch_user(user_id: int):
        return await db.async_get(User, user_id)

    tasks = [fetch_user(uid) for uid in user_ids]
    return await asyncio.gather(*tasks)
```

### Transaction Processing Pattern

```python
# ❌ Bad: Missing transaction protection
def transfer_money(from_id: int, to_id: int, amount: float):
    from_account = db.query(Account).get(from_id)
    from_account.balance -= amount
    db.commit()  # First commit

    to_account = db.query(Account).get(to_id)
    to_account.balance += amount
    db.commit()  # If this fails, previous already committed

# ✅ Good: Use transactions
def transfer_money(from_id: int, to_id: int, amount: float):
    try:
        with db.transaction():  # Auto rollback
            from_account = db.query(Account).get(from_id)
            to_account = db.query(Account).get(to_id)

            from_account.balance -= amount
            to_account.balance += amount

            if from_account.balance < 0:
                raise ValueError("Insufficient balance")

            db.commit()
    except Exception as e:
        db.rollback()
        raise
```

### Caching Strategy Pattern

```python
from functools import lru_cache
import hashlib
import json

class DataService:
    # ❌ Bad: Query database every time
    def get_user(self, user_id: int):
        return db.query(User).get(user_id)

    # ✅ Good: Use in-memory cache
    @lru_cache(maxsize=1000)
    def get_user_cached(self, user_id: int):
        return db.query(User).get(user_id)

    # ✅ Better: Redis cache + invalidation strategy
    def get_user_with_cache(self, user_id: int):
        cache_key = f"user:{user_id}"

        # Try to get from cache
        cached = redis.get(cache_key)
        if cached:
            return User.parse_raw(cached)

        # Cache miss, query database
        user = db.query(User).get(user_id)
        if user:
            # Write to cache, 5 minute expiration
            redis.setex(cache_key, 300, user.json())

        return user

    def invalidate_user_cache(self, user_id: int):
        """Clear cache when user info is updated"""
        cache_key = f"user:{user_id}"
        redis.delete(cache_key)
```

### Error Handling Pattern

```python
# ❌ Bad: Silent failure
def process_payment(amount: float):
    try:
        payment_gateway.charge(amount)
    except Exception as e:
        log.error(f"Payment failed: {e}")
        # No handling, caller doesn't know about failure

# ✅ Good: Explicit error handling
class PaymentError(Exception):
    """Base payment error class"""
    pass

class InsufficientFundsError(PaymentError):
    """Insufficient funds"""
    pass

def process_payment(amount: float) -> Receipt:
    """Process payment, return receipt

    Raises:
        InsufficientFundsError: Insufficient funds
        PaymentError: Other payment errors
    """
    try:
        result = payment_gateway.charge(amount)
        return Receipt.from_gateway_result(result)
    except InsufficientFunds as e:
        log.warning(f"Insufficient funds: {amount}")
        raise InsufficientFundsError(f"Insufficient funds: {amount}") from e
    except PaymentGatewayError as e:
        log.error(f"Payment gateway error: {e}")
        raise PaymentError("Payment service temporarily unavailable") from e
```

## Delivery Checklist

### Code Delivery
- [ ] Code meets standards
- [ ] Sufficient tests
- [ ] No obvious bugs
- [ ] Acceptable performance

### Documentation Delivery
- [ ] Complete API documentation
- [ ] Clear usage instructions
- [ ] Changelog updated
- [ ] Architecture documentation updated

### Deployment Delivery
- [ ] Deployment scripts prepared
- [ ] Monitoring configured
- [ ] Rollback plan prepared
- [ ] Operations documentation updated

## Quality Standards

### Code Quality
- Unit test coverage ≥ 80%
- Code review approved
- No high-risk security vulnerabilities
- Performance benchmarks met

### Documentation Quality
- Complete API documentation
- Clear usage examples
- Troubleshooting guide
- Complete operations manual

### Delivery Quality
- On-time delivery
- Complete requirements implementation
- User acceptance passed
- Stable operation

## Quick Reference Templates

### Git Commit Message Template

```bash
# Feature development
git commit -m "feat(module): description

Add new feature for [purpose].

- Implementation detail 1
- Implementation detail 2

Closes #123"

# Bug fix
git commit -m "fix(module): description

Fix bug where [problem].

Root cause: [analysis]
Solution: [fix applied]

Fixes #456"

# Performance optimization
git commit -m "perf(module): description

Optimize [operation] by [method].

Before: O(n²)
After: O(n)

Results: 50% faster"
```

### PR Description Template

```markdown
## Feature Description
[Concisely describe implemented functionality]

## Change Type
- [ ] New feature (feat)
- [ ] Bug fix (fix)
- [ ] Performance optimization (perf)
- [ ] Refactor (refactor)
- [ ] Documentation update (docs)
- [ ] Test (test)

## Related Issue
Closes #[issue_number]

## Implementation Details
### Architecture Changes
- [ ] No architecture changes
- [ ] Has architecture changes (see architecture diagram)

### Database Changes
- [ ] No database changes
- [ ] Has database changes:
  ```sql
  -- Migration script
  ```

### API Changes
- [ ] No API changes
- [ ] Has API changes:
  - New endpoint: `POST /api/xxx`
  - Modified endpoint: `PUT /api/xxx`
  - Deprecated endpoint: `DELETE /api/xxx` (Reason: xxx)

## Testing
- [ ] Unit tests added (`pytest tests/`)
- [ ] Integration tests added
- [ ] E2E tests added
- [ ] Test coverage ≥ 80%

### Manual Test Scenarios
1. Scenario 1: [description]
2. Scenario 2: [description]

## Documentation
- [ ] API documentation updated
- [ ] README updated
- [ ] CHANGELOG updated
- [ ] Architecture documentation updated

## Screenshots/Demo
[If UI feature, add screenshots or GIF]

## Deployment Instructions
### Environment Variables
```bash
NEW_FEATURE_ENABLED=true
NEW_FEATURE_API_KEY=xxx
```

### Database Migration
```bash
alembic upgrade head
```

### Configuration Changes
None / [Describe configuration file changes]

## Review Points
Please focus on:
1. [Review point 1]
2. [Review point 2]
3. [Review point 3]

## Checklist
- [ ] Code meets project standards
- [ ] Self-review completed
- [ ] Code formatted (`black .`)
- [ ] Linter checks passed (`flake8 .`)
- [ ] Type checks passed (`mypy .`)
- [ ] All tests passed (`pytest`)
```

### Requirements Clarification Questionnaire Template

```markdown
## Requirements Clarification Questionnaire

### Feature Scope
1. **Core Features**: [Must-have functionality]
2. **Extended Features**: [Optional functionality]
3. **Future Considerations**: [Explicitly what NOT to do]

### User Scenarios
1. **Target Users**: [Who uses this feature]
2. **Usage Scenarios**: [When to use]
3. **Usage Frequency**: [High/medium/low frequency feature]

### Feature Constraints
1. **Performance Requirements**:
   - Response time: [specific value]
   - Concurrent users: [specific value]
   - Data volume: [specific value]

2. **Compatibility Requirements**:
   - Browser support: [Chrome/Firefox/Safari, etc.]
   - Mobile support: [iOS/Android]
   - Backward compatibility: [Is it needed]

3. **Security Requirements**:
   - Authentication requirements: [Who can access]
   - Data sensitivity: [Public/internal/confidential]
   - Audit requirements: [Is audit logging needed]

### Acceptance Criteria
1. **Functional Acceptance**:
   - [ ] Scenario 1 works correctly
   - [ ] Scenario 2 works correctly
   - [ ] Boundary conditions handled correctly

2. **Performance Acceptance**:
   - [ ] Response time ≤ [X]ms
   - [ ] Throughput ≥ [X] req/s

3. **Quality Acceptance**:
   - [ ] Test coverage ≥ 80%
   - [ ] No known bugs
   - [ ] Code review approved

### Dependencies
1. **Upstream Dependencies**: [Which systems/services depend on]
2. **Downstream Impact**: [Which systems/services are affected]
3. **Technical Dependencies**: [Which third-party libraries are needed]

### Time Constraints
1. **Expected Release Date**: [specific date]
2. **Hard Deadline**: [if any]
3. **Phased Delivery**: [Can it be released in phases]
```

## Technology Selection Decision Tree

```
Start
  │
  ├─ Need to store user data?
  │   ├─ Yes → Structured data?
  │   │   ├─ Yes → Relational database (PostgreSQL/MySQL)
  │   │   └─ No → NoSQL (MongoDB/Redis)
  │   └─ No → Continue
  │
  ├─ Need real-time communication?
  │   ├─ Yes → WebSocket (Socket.io)
  │   └─ No → REST API
  │
  ├─ Need to handle high concurrency?
  │   ├─ Yes → Async framework (Node.js/FastAPI/Tornado)
  │   └─ No → Sync framework (Django/Express)
  │
  ├─ Need complex business logic?
  │   ├─ Yes → Static type language (TypeScript/Python+type annotations)
  │   └─ No → Dynamic language acceptable
  │
  └─ Need rapid prototype?
      ├─ Yes → High-level framework (Django/Rails)
      └─ No → Flexible framework (Flask/Express)
```

## Risk Assessment Matrix

```markdown
## Risk Identification and Assessment

| Risk | Probability | Impact | Risk Level | Mitigation | Owner |
|------|-------------|--------|------------|------------|-------|
| Third-party API unstable | Medium | High | 🔴High | Retry mechanism+fallback plan | @Zhang |
| Performance below target | Low | High | 🟡Medium | Early performance test+optimization | @Li |
| Frequent requirement changes | High | Medium | 🟡Medium | Lock requirements+change process | @Product |
| Slow technical breakthrough | Medium | Medium | 🟡Medium | Technical research+expert consultation | @Wang |

### Risk Level Definitions
- 🔴 High risk: High impact + Medium/High probability → Need immediate response plan
- 🟡 Medium risk: Medium impact + Medium probability or High impact + Low probability → Need monitoring
- 🟢 Low risk: Low impact or Low probability → Record and review periodically

### Response Strategies
- **Avoid**: Change plan to avoid risk
- **Mitigate**: Reduce probability or impact
- **Transfer**: Outsource or buy insurance
- **Accept**: Accept risk and prepare contingency plan
```

## Development Efficiency Tips

### IDE Configuration Optimization

**Python Development**
```json
// .vscode/settings.json
{
    "python.linting.enabled": true,
    "python.linting.flake8Enabled": true,
    "python.linting.mypyEnabled": true,
    "python.formatting.provider": "black",
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
        "source.organizeImports": true
    },
    "python.testing.pytestEnabled": true,
    "python.testing.pytestArgs": [
        "--cov=.",
        "--cov-report=term-missing"
    ]
}
```

**TypeScript Development**
```json
// .vscode/settings.json
{
    "typescript.tsdk": "node_modules/typescript/lib",
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
        "source.fixAll.eslint": true
    },
    "eslint.validate": [
        "javascript",
        "javascriptreact",
        "typescript",
        "typescriptreact"
    ]
}
```

### Command Line Aliases

```bash
# ~/.bashrc or ~/.zshrc
alias dev-test='pytest --cov=. --cov-report=term-missing'
alias dev-lint='flake8 . && mypy .'
alias dev-format='black . && isort .'
alias dev-check='dev-lint && dev-test'
alias dev-clean='find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true'

# Git aliases
alias gs='git status'
alias ga='git add'
alias gc='git commit -m'
alias gp='git push'
alias gco='git checkout'
alias glog='git log --oneline --graph --decorate'
```

### Development Scripts

```bash
#!/bin/bash
# scripts/dev.sh - Quick development environment startup

set -e

echo "🚀 Starting development environment..."

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
echo "📦 Installing dependencies..."
pip install -q -e ".[dev]"

# Run database migrations
echo "🗄️ Running migrations..."
alembic upgrade head

# Start development server
echo "🌟 Starting service..."
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Performance Benchmark Template

```python
import time
import statistics
from functools import wraps

def benchmark(func):
    """Performance test decorator"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        times = []
        for _ in range(100):  # Run 100 times
            start = time.perf_counter()
            result = func(*args, **kwargs)
            times.append(time.perf_counter() - start)

        avg = statistics.mean(times)
        median = statistics.median(times)
        p99 = statistics.quantiles(times, n=100)[98]  # P99

        print(f"{func.__name__} performance:")
        print(f"  Average: {avg*1000:.2f}ms")
        print(f"  Median: {median*1000:.2f}ms")
        print(f"  P99: {p99*1000:.2f}ms")

        return result
    return wrapper

# Usage
@benchmark
def process_data(data):
    # Process logic
    return result
```

## Monitoring Metrics Definition

```python
# Key Performance Indicators (KPI)
METRICS = {
    "Performance Metrics": {
        "response_time_p50": "< 200ms",
        "response_time_p95": "< 500ms",
        "response_time_p99": "< 1000ms",
        "throughput": "> 1000 req/s",
        "error_rate": "< 0.1%",
    },
    "Business Metrics": {
        "daily_active_users": "Define per business",
        "conversion_rate": "Define per business",
        "feature_usage_rate": "> 60%",
    },
    "Resource Metrics": {
        "cpu_usage": "< 70%",
        "memory_usage": "< 80%",
        "disk_io": "< 70%",
        "network_io": "< 70%",
    },
    "Availability Metrics": {
        "uptime": "> 99.9%",
        "mttr": "< 1 hour",  # Mean Time To Repair
        "mtbf": "> 720 hours",  # Mean Time Between Failures
    }
}
```

## Learning Path Recommendations

### Python Developers
1. **Basics**: Python syntax, data structures, algorithms
2. **Web Frameworks**: FastAPI/Flask/Django
3. **Databases**: SQLAlchemy, PostgreSQL
4. **Testing**: pytest, mock, coverage
5. **Async Programming**: asyncio, aiohttp
6. **Performance Optimization**: cProfile, memory_profiler
7. **Deployment**: Docker, Kubernetes, CI/CD

### Frontend Developers
1. **Basics**: HTML/CSS/JavaScript
2. **Frameworks**: React/Vue/Angular
3. **State Management**: Redux/Vuex/NgRx
4. **Build Tools**: Webpack/Vite
5. **Testing**: Jest/Cypress/Playwright
6. **Performance Optimization**: Code Splitting, Lazy Loading
7. **Deployment**: Vercel/Netlify/CDN

### Full-stack Developers
1. **Frontend**: React + TypeScript
2. **Backend**: Node.js/Python/FastAPI
3. **Database**: PostgreSQL + Redis
4. **DevOps**: Docker + CI/CD
5. **Monitoring**: Prometheus + Grafana
6. **Logging**: ELK Stack/Loki
7. **Security**: OAuth2/JWT/HTTPS
```
