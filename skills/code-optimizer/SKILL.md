# Code Optimizer - Multi-Dimensional Code Optimization Guide

Comprehensive code optimization skill covering 8 dimensions: performance, readability, maintainability, security, logging, code cleanup, standards compliance, and code quality - elevating code from "working" to "elegant".

## Use Cases

- Code needs comprehensive optimization
- Performance bottleneck analysis and optimization
- Code readability improvement
- Technical debt cleanup
- Code quality enhancement
- Security vulnerability fixes
- Logging system optimization

## Usage

### Method 1: Comprehensive Code Optimization

```
Please help me comprehensively optimize this code, covering all dimensions

[paste code]
```

### Method 2: Dimension-Specific Optimization

```
Please optimize this code for [performance/readability/maintainability/security/logging]

[paste code]
```

### Method 3: Problem-Oriented Optimization

```
This code runs too slow, please help optimize performance
This code is hard to understand, please help refactor
This code has security vulnerabilities, please fix them
```

### Method 4: Code Health Check

```
Please do a health check on this code and tell me what can be optimized

[paste code]
```

---

## Optimization Dimension Framework

```
Code Optimization
├── 🚀 Performance Optimization
│   ├── Algorithm complexity optimization
│   ├── Data structure selection
│   ├── Caching strategies
│   ├── Concurrency/async
│   └── Database optimization
│
├── 📖 Readability Optimization
│   ├── Naming optimization
│   ├── Function extraction
│   ├── Code deduplication
│   ├── Comment optimization
│   └── Structure optimization
│
├── 🔧 Maintainability Optimization
│   ├── Decoupling and abstraction
│   ├── Single responsibility
│   ├── Dependency injection
│   ├── Configuration management
│   └── Magic number elimination
│
├── 🛡️ Security Optimization
│   ├── Injection protection
│   ├── Sensitive data protection
│   ├── Input validation
│   └── Access control
│
├── ✨ Code Quality
│   ├── Type safety
│   ├── Error handling
│   ├── Resource management
│   └── Logging optimization
│
├── 📝 Logging Optimization
│   ├── Log level appropriateness
│   ├── Critical point log coverage
│   ├── Log volume control
│   └── Sensitive information masking
│
├── 🧹 Code Cleanup
│   ├── Unused code detection
│   ├── Dead code identification
│   ├── Commented code cleanup
│   ├── Unused import cleanup
│   └── Debug code cleanup
│
└── 📏 Standards Compliance
    ├── Code standards checking
    ├── Lint rule verification
    ├── Formatting checks
    └── Automated fixes
```

---

## Optimization Modes Detail

### 🚀 Performance Optimization Modes

#### Mode 1: Algorithm Complexity Optimization

**Problem: O(n²) nested loops**
```python
# ❌ Before: O(n²)
def find_common_items(list1, list2):
    common = []
    for item1 in list1:
        for item2 in list2:
            if item1 == item2:
                common.append(item1)
    return common
```

**Optimization: O(n) using sets**
```python
# ✅ Optimized: O(n)
def find_common_items(list1: list, list2: list) -> list:
    """Find common elements between two lists"""
    return list(set(list1) & set(list2))
```

**Benefit**: Time complexity reduced from O(n²) to O(n), ~1000x faster for 1000 elements

---

#### Mode 2: Lazy Evaluation

**Problem: Loading all data into memory at once**
```python
# ❌ Before: Load all
def process_large_file(filename: str):
    with open(filename) as f:
        lines = f.readlines()  # Load all
    results = [process(line) for line in lines]
    return results
```

**Optimization: Process line by line**
```python
# ✅ Optimized: Lazy processing
def process_large_file(filename: str):
    """Process large file line by line to save memory"""
    with open(filename) as f:
        for line in f:
            yield process(line)
```

**Benefit**: Memory usage reduced from O(n) to O(1), can handle GB-scale files

---

#### Mode 3: Caching Optimization

**Problem: Repeated computation**
```python
# ❌ Before: Repeated computation
def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# fibonacci(40) needs billions of calculations
```

**Optimization: Memoization cache**
```python
# ✅ Optimized: Use memoization
from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci(n: int) -> int:
    """Calculate Fibonacci sequence (with cache)"""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# fibonacci(40) completes instantly
```

**Benefit**: Time complexity reduced from O(2ⁿ) to O(n)

---

### 📖 Readability Optimization Modes

#### Mode 1: Naming Optimization

**Problem: Ambiguous variable names**
```python
# ❌ Before: Ambiguous naming
def d(x, y, z):
    return x * y * (1 - z/100)
```

**Optimization: Clear naming**
```python
# ✅ Optimized: Semantic naming
def calculate_discounted_price(
    original_price: float,
    quantity: int,
    discount_percentage: float,
) -> float:
    """Calculate total price after discount"""
    return original_price * quantity * (1 - discount_percentage / 100)
```

---

#### Mode 2: Function Extraction

**Problem: Long functions (50+ lines)**
```python
# ❌ Before: Long function
def process_order(order):
    # 20 lines validation
    # 20 lines processing
    # 10 lines notification
```

**Optimization: Split functions**
```python
# ✅ Optimized: Separate concerns
def process_order(order: Order) -> Receipt:
    """Process order (orchestration function)"""
    validate_order(order)
    result = calculate_order(order)
    save_order(result)
    notify_customer(result)
    return result
```

---

#### Mode 3: Early Return

**Problem: Deep nesting**
```python
# ❌ Before: 4-level nesting
def process(user):
    if user:
        if user.is_active:
            if user.has_permission:
                # Main logic
                return result
    return None
```

**Optimization: Flat structure**
```python
# ✅ Optimized: Early return
def process(user: User) -> Optional[Result]:
    """Process user request"""
    if not user:
        return None
    if not user.is_active:
        return None
    if not user.has_permission:
        return None
    # Main logic (no nesting)
    return result
```

---

### 🧹 Code Cleanup Modes

#### Mode 1: Remove Unused Imports

**Problem: Many unused imports**
```python
# ❌ Before
import os
import sys
import json
import pandas as pd  # Unused
import numpy as np   # Unused

def process_data(data: list) -> int:
    return len(data)
```

**Optimization: Only import what's needed**
```python
# ✅ Optimized
def process_data(data: list) -> int:
    """Process data and return count"""
    return len(data)
```

**Auto cleanup tools**:
```bash
# Python
autoflake --remove-all-unused-imports --in-place file.py
isort --remove-all-unused-imports file.py

# JavaScript
eslint --fix file.js
```

---

#### Mode 2: Clean Commented Code

**Problem: Keep lots of commented code**
```python
# ❌ Before
def calculate_total(items):
    # total = 0
    # for item in items:
    #     total += item.price
    # return total

    return sum(item.price for item in items)
```

**Optimization: Delete commented code**
```python
# ✅ Optimized
def calculate_total(items: list[Item]) -> float:
    """Calculate total price"""
    return sum(item.price for item in items)

# Old code can be found in Git history, no need to keep commented code
```

---

#### Mode 3: Clean Debug Code

**Problem: Leftover debug statements**
```python
# ❌ Before
def process_order(order):
    print(f"DEBUG: order = {order}")
    result = calculate(order)
    print(f"DEBUG: result = {result}")
    return result
```

**Optimization: Use logging**
```python
# ✅ Optimized
import logging

logger = logging.getLogger(__name__)

def process_order(order: Order) -> Result:
    """Process order"""
    logger.debug(f"Processing order: {order.id}")
    result = calculate(order)
    logger.debug(f"Calculation result: {result}")
    return result
```

---

#### Dead Code Detection

**Use tools to detect dead code**:
```bash
# Python: vulture
pip install vulture
vulture mycode.py --min-confidence 80

# Output example:
# mycode.py:10: unused function 'deprecated_method' (100%)
# mycode.py:25: unused variable 'unused_var' (60%)

# JavaScript: unimported
npm install -g unimported
unimported include "*.js" --exclude "node_modules/**"
```

---

### 📏 Standards Compliance Optimization

#### Mode 1: Integrate Code Standards Check

**Optimization workflow**:
```
Code optimization request
    ↓
┌─────────────────┐
│ 1. Code cleanup │ → Delete unused code, unused imports
└────────┬────────┘
         ↓
┌─────────────────┐
│ 2. Call standards │ → /skill code-standards-checker
│    check         │
└────────┬────────┘
         ↓
┌─────────────────┐
│ 3. Auto-fix     │ → Apply auto-fix suggestions
└────────┬────────┘
         ↓
┌─────────────────┐
│ 4. Manual review│ → Handle non-auto-fixable issues
└─────────────────┘
```

---

### 📝 Logging Optimization Modes

#### Principle 1: Critical paths must have logging

```python
# ❌ Bad: Critical operations have no logging
def process_payment(user_id: int, amount: float):
    result = payment_gateway.charge(amount)
    return result

# ✅ Good: Critical operations have logging
def process_payment(user_id: int, amount: float) -> Receipt:
    """Process payment"""
    logger.info(f"Starting payment: user_id={user_id}, amount={amount}")

    try:
        result = payment_gateway.charge(amount)
        logger.info(f"Payment successful: user_id={user_id}, transaction_id={result.id}")
        return result
    except PaymentError as e:
        logger.error(f"Payment failed: user_id={user_id}, error={str(e)}")
        raise
```

---

#### Principle 2: Log volume control

```python
# ❌ Bad: Logging info in loop causes log explosion
def process_batch(users: list[User]):
    for user in users:
        logger.info(f"Processing user: {user.id}")  # 1M users = 1M log lines
        process_user(user)

# ✅ Good: Batch summary information
def process_batch(users: list[User]):
    logger.info(f"Starting batch processing: total={len(users)}")

    success_count = 0
    for user in users:
        try:
            process_user(user)
            success_count += 1
        except Exception as e:
            logger.warning(f"User processing failed: user_id={user.id}, error={e}")

    logger.info(f"Batch processing completed: success={success_count}, failed={len(users)-success_count}")
```

---

#### Principle 3: Sensitive information masking

```python
# ❌ Bad: Logging sensitive information in plain text
logger.info(f"User login: username={username}, password={password}")
logger.info(f"Payment info: card={card_number}, cvv={cvv}")

# ✅ Good: Mask sensitive data
logger.info(f"User login: username={username}, password={'*' * len(password)}")
logger.info(f"Payment info: card={mask_card(card_number)}, cvv=***")

def mask_card(card_number: str) -> str:
    """Mask card number: show first 4 and last 4 digits"""
    if len(card_number) < 8:
        return "****"
    return f"{card_number[:4]}{'*' * (len(card_number) - 8)}{card_number[-4:]}"
```

---

### 🛡️ Security Optimization Modes

#### Mode 1: SQL injection protection

```python
# ❌ Bad: String concatenation
query = f"SELECT * FROM users WHERE name = '{user_input}'"
cursor.execute(query)

# ✅ Good: Parameterized query
query = "SELECT * FROM users WHERE name = %s"
cursor.execute(query, (user_input,))
```

---

#### Mode 2: Sensitive data protection

```python
# ❌ Bad: Log plaintext password
logger.info(f"User login: {username}, password={password}")

# ✅ Good: Mask sensitive data
logger.info(f"User login: {username}, password={'*' * len(password)}")
```

---

### 🔧 Maintainability Optimization Modes

#### Mode 1: Dependency injection

```python
# ❌ Bad: Hardcoded dependency
class UserService:
    def __init__(self):
        self.db = Database()  # Hardcoded

# ✅ Good: Dependency injection
class UserService:
    def __init__(self, db: Database):
        self.db = db  # Injected from outside
```

---

#### Mode 2: Strategy pattern

```python
# ❌ Bad: if-else branches
def calculate_price(order, customer_type):
    if customer_type == "vip":
        return order.total * 0.8
    elif customer_type == "regular":
        return order.total * 0.95
    else:
        return order.total

# ✅ Good: Strategy pattern
class PricingStrategy(ABC):
    @abstractmethod
    def calculate(self, order: Order) -> float:
        pass

class VipPricing(PricingStrategy):
    def calculate(self, order: Order) -> float:
        return order.total * 0.8

class RegularPricing(PricingStrategy):
    def calculate(self, order: Order) -> float:
        return order.total * 0.95
```

---

### 🚀 C Language Performance Optimization Modes

#### Mode 1: Avoid unnecessary memory allocation

**Problem: Frequent memory allocation**
```c
// ❌ Bad: Allocates memory on every call
char* get_user_name(int user_id) {
    char* name = malloc(100);  // Allocates every time
    // Query user name
    return name;
}
```

**Optimization: Use static buffer or caller provides buffer**
```c
// ✅ Good: Caller provides buffer
int get_user_name(int user_id, char* buffer, size_t size) {
    /* Query user name and write to buffer */
    return snprintf(buffer, size, "user_%d", user_id);
}

// Usage:
char name[100];
get_user_name(user_id, name, sizeof(name));
```

---

#### Mode 2: Loop optimization

**Problem: Repeated calculation in loop**
```c
// ❌ Bad: Calculates strlen in every loop iteration
void process_string(const char* str) {
    for (int i = 0; i < strlen(str); i++) {
        // Process character
    }
}
```

**Optimization: Cache string length**
```c
// ✅ Good: Cache string length
void process_string(const char* str) {
    size_t len = strlen(str);
    for (size_t i = 0; i < len; i++) {
        // Process character
    }
}
```

---

#### Mode 3: Memory alignment optimization

**Problem: Frequently accessed struct not aligned**
```c
// ❌ Bad: Member order may cause padding
struct User {
    char name[50];  // 50 bytes
    int id;         // 4 bytes + 2 bytes padding
    bool active;    // 1 byte + 3 bytes padding
};  // Total: 60 bytes
```

**Optimization: Sort members by size**
```c
// ✅ Good: Reduce padding
struct User {
    int id;         // 4 bytes
    bool active;    // 1 byte + 1 byte padding
    char name[50];  // 50 bytes
};  // Total: 56 bytes
```

---

### 🚀 Go Language Performance Optimization Modes

#### Mode 1: Avoid unnecessary memory allocation

**Problem: Frequent allocation in loop**
```go
// ❌ Bad: Allocates new slice in every loop iteration
func processItems(items []int) []string {
    var result []string
    for _, item := range items {
        result = append(result, fmt.Sprintf("item_%d", item))
    }
    return result
}
```

**Optimization: Pre-allocate capacity**
```go
// ✅ Good: Pre-allocate capacity
func processItems(items []int) []string {
    result := make([]string, 0, len(items))  // Pre-allocate
    for _, item := range items {
        result = append(result, fmt.Sprintf("item_%d", item))
    }
    return result
}
```

---

#### Mode 2: Use strings.Builder for string concatenation

**Problem: Using + to concatenate strings**
```go
// ❌ Bad: Using + creates new string every time
func buildString(parts []string) string {
    result := ""
    for _, part := range parts {
        result += part  // Allocates new memory each time
    }
    return result
}
```

**Optimization: Use strings.Builder**
```go
// ✅ Good: Use Builder
import "strings"

func buildString(parts []string) string {
    var builder strings.Builder
    builder.Grow(len(parts) * 10)  // Pre-estimate capacity
    for _, part := range parts {
        builder.WriteString(part)
    }
    return builder.String()
}
```

---

#### Mode 3: Concurrency optimization

**Problem: Serial processing**
```go
// ❌ Bad: Serial processing
func processUrls(urls []string) []string {
    var results []string
    for _, url := range urls {
        results = append(results, fetchUrl(url))
    }
    return results
}
```

**Optimization: Use goroutine for concurrency**
```go
// ✅ Good: Concurrent processing
func processUrls(urls []string) []string {
    results := make([]string, len(urls))
    var wg sync.WaitGroup

    for i, url := range urls {
        wg.Add(1)
        go func(idx int, u string) {
            defer wg.Done()
            results[idx] = fetchUrl(u)
        }(i, url)
    }

    wg.Wait()
    return results
}
```

---

### 🚀 JavaScript Performance Optimization Modes

#### Mode 1: Avoid DOM manipulation

**Problem: Frequent DOM operations in loop**
```javascript
// ❌ Bad: Manipulates DOM in every loop iteration
function addItems(items) {
    items.forEach(item => {
        const div = document.createElement('div');
        div.textContent = item;
        document.body.appendChild(div);  // Triggers reflow each time
    });
}
```

**Optimization: Batch DOM operations**
```javascript
// ✅ Good: Use DocumentFragment
function addItems(items) {
    const fragment = document.createDocumentFragment();

    items.forEach(item => {
        const div = document.createElement('div');
        div.textContent = item;
        fragment.appendChild(div);  // Does not trigger reflow
    });

    document.body.appendChild(fragment);  // Triggers reflow only once
}
```

---

#### Mode 2: Use event delegation

**Problem: Bind event to every element**
```javascript
// ❌ Bad: Bind event to every button
document.querySelectorAll('.button').forEach(btn => {
    btn.addEventListener('click', handleClick);
});
```

**Optimization: Event delegation**
```javascript
// ✅ Good: Use event delegation
document.addEventListener('click', (e) => {
    if (e.target.matches('.button')) {
        handleClick(e);
    }
});
```

---

#### Mode 3: Debounce and throttle

**Problem: Frequently triggered events**
```javascript
// ❌ Bad: Sends request on every input
input.addEventListener('input', (e) => {
    fetch(`/search?q=${e.target.value}`);
});
```

**Optimization: Debounce**
```javascript
// ✅ Good: Use debounce
function debounce(fn, delay) {
    let timeoutId;
    return function(...args) {
        clearTimeout(timeoutId);
        timeoutId = setTimeout(() => fn.apply(this, args), delay);
    };
}

input.addEventListener('input', debounce((e) => {
    fetch(`/search?q=${e.target.value}`);
}, 300));
```

---

### 🚀 Java Performance Optimization Modes

#### Mode 1: Use StringBuilder for string concatenation

**Problem: Using + in loop**
```java
// ❌ Bad: Using + creates new String object every time
String result = "";
for (int i = 0; i < 1000; i++) {
    result += "item_" + i;  // Creates new object each time
}
return result;
```

**Optimization: Use StringBuilder**
```java
// ✅ Good: Use StringBuilder
StringBuilder sb = new StringBuilder(1000 * 10);  // Pre-estimate capacity
for (int i = 0; i < 1000; i++) {
    sb.append("item_").append(i);
}
return sb.toString();
```

---

#### Mode 2: Avoid boxing/unboxing

**Problem: Using wrapper types**
```java
// ❌ Bad: Frequent boxing/unboxing
List<Integer> numbers = new ArrayList<>();
int sum = 0;
for (Integer num : numbers) {
    sum += num;  // Unboxes every time
}
```

**Optimization: Use primitive types**
```java
// ✅ Good: Use primitive types
int[] numbers = new int[1000];
int sum = 0;
for (int num : numbers) {
    sum += num;  // No boxing/unboxing
}
```

---

#### Mode 3: Use Stream API optimization

**Problem: Imperative loop**
```java
// ❌ Bad: Imperative style
List<String> filtered = new ArrayList<>();
for (User user : users) {
    if (user.getAge() >= 18) {
        filtered.add(user.getName());
    }
}
```

**Optimization: Declarative Stream**
```java
// ✅ Good: Stream API (can be parallelized)
List<String> filtered = users.stream()
    .filter(user -> user.getAge() >= 18)
    .map(User::getName)
    .collect(Collectors.toList());

// Parallel processing for large datasets
List<String> filtered = users.parallelStream()
    .filter(user -> user.getAge() >= 18)
    .map(User::getName)
    .collect(Collectors.toList());
```

---

### 🔧 Shell Script Optimization Modes

#### Mode 1: Avoid subprocess creation

**Problem: Frequent subprocess creation**
```bash
# ❌ Bad: Calling external commands in loop
while read line; do
    count=$(echo "$line" | wc -w)  # Creates 2 subprocesses
    echo $count
done < file.txt
```

**Optimization: Use built-in commands**
```bash
# ✅ Good: Use bash built-in features
while read -r line; do
    set -- $line  # Parameter splitting
    echo $#       # Parameter count
done < file.txt
```

---

#### Mode 2: Avoid using cat

**Problem: Unnecessary cat**
```bash
# ❌ Bad: UOC (Useless Use of Cat)
cat file.txt | while read line; do
    echo "$line"
done
```

**Optimization: Direct redirection**
```bash
# ✅ Good: Direct redirection
while read -r line; do
    echo "$line"
done < file.txt
```

---

#### Mode 3: Batch processing

**Problem: Line-by-line processing is slow**
```bash
# ❌ Bad: Process line by line
while read user; do
    id=$(echo "$user" | cut -d: -f1)
    name=$(echo "$user" | cut -d: -f2)
    process "$id" "$name"
done < users.txt
```

**Optimization: Batch processing**
```bash
# ✅ Good: Use awk for batch processing
awk -F: '{
    system("process " $1 " " $2)
}' users.txt

# Or parallel processing
while IFS=: read -r id name; do
    process "$id" "$name" &
done < users.txt
wait  # Wait for all background processes
```

---

### 📋 YAML Configuration Optimization Modes

#### Mode 1: Avoid deep nesting

**Problem: Too deep nesting**
```yaml
# ❌ Bad: 5 levels of nesting
server:
  config:
    database:
      connection:
        pool:
          max: 100
```

**Optimization: Flatten structure**
```yaml
# ✅ Good: Flatten structure
server:
  database_pool_max: 100
  database_pool_min: 10
  database_timeout: 30
```

---

#### Mode 2: Use anchors and aliases

**Problem: Duplicate configuration**
```yaml
# ❌ Bad: Lots of duplication
service1:
  url: https://api.example.com
  timeout: 30
  retry: 3

service2:
  url: https://api.example.com
  timeout: 30
  retry: 3
```

**Optimization: Use anchors and aliases**
```yaml
# ✅ Good: Use anchors and aliases
defaults: &api-config
  url: https://api.example.com
  timeout: 30
  retry: 3

service1:
  <<: *api-config

service2:
  <<: *api-config
```

---

#### Mode 3: Environment variable separation

**Problem: Hardcoded configuration**
```yaml
# ❌ Bad: Hardcoded sensitive information
database:
  password: "plain_text_password"
  api_key: "secret_key_123"
```

**Optimization: Use environment variables**
```yaml
# ✅ Good: Reference environment variables
database:
  password: ${DB_PASSWORD}
  api_key: ${API_KEY}

# Provide default values
database:
  password: ${DB_PASSWORD:-default}
  timeout: ${DB_TIMEOUT:-30}
```

---

## Code Optimization Checklist

### 🧹 Code Cleanup
- [ ] **Remove unused imports**
  - [ ] Python: `autoflake --remove-all-unused-imports`
  - [ ] JavaScript: `eslint --fix`
- [ ] **Remove dead code**
  - [ ] Uncalled functions/methods
  - [ ] Unused variables/constants
  - [ ] Deprecated functionality
- [ ] **Clean commented code**
  - [ ] Large blocks of commented code (Git has history)
- [ ] **Clean debug code**
  - [ ] `print()` debug statements
  - [ ] `console.log()` debug statements
- [ ] **Clean empty implementations**
  - [ ] Empty functions or functions with only `pass`

### 📏 Standards Compliance
- [ ] **Call code standards check skill**
  - [ ] `/skill code-standards-checker`
- [ ] **Code formatting**
  - [ ] Python: `black .`
  - [ ] JavaScript: `prettier --write .`
- [ ] **Lint checking**
  - [ ] Python: `flake8 .` / `pylint .`
  - [ ] JavaScript: `eslint .`
- [ ] **Type checking**
  - [ ] Python: `mypy .`
  - [ ] TypeScript: `tsc --noEmit`

### Performance Dimensions
- [ ] Algorithm complexity reasonable (avoid O(n²) and above)
- [ ] Can caching be utilized
- [ ] Database queries optimized (N+1 problem)
- [ ] Use lazy evaluation for large datasets

### Readability Dimensions
- [ ] Variable/function names clear
- [ ] Functions not too long (< 50 lines)
- [ ] No duplicate code
- [ ] Nesting level not too deep (< 3 levels)
- [ ] Comments explain "why" not "what"
- [ ] Functions have complete docstrings

### Logging Optimization
- [ ] Critical business nodes have info logs
- [ ] No excessive meaningless info logs
- [ ] Errors have error logs
- [ ] Sensitive information masked in logs
- [ ] Log levels used appropriately

### Security Dimensions
- [ ] Input validated
- [ ] Sensitive data protected
- [ ] SQL/command injection protection
- [ ] Permissions checked

---

## Post-Optimization Testing Workflow

**Important**: Code optimization must undergo complete testing verification to ensure optimization doesn't break existing functionality.

### 1. Automated Testing

```bash
# Run complete test suite
pytest tests/ -v

# Check test coverage
pytest --cov=. --cov-report=term-missing

# Ensure coverage doesn't decrease
pytest --cov=. --cov-fail-under=80
```

### 2. Performance Verification

```bash
# If optimization involves performance, run benchmarks
python -m pytest tests/test_performance.py -v

# Or use custom benchmark tests
python benchmark/benchmark_optimized_code.py
```

### 3. Code Quality Verification

```bash
# Format check
black . --check

# Lint check
flake8 . --max-line-length=100

# Type check
mypy .
```

### 4. Manual Function Verification

- [ ] Core functionality works correctly
- [ ] Boundary condition tests pass
- [ ] Error handling correct
- [ ] Optimized performance actually improved

### 5. Pre-commit Confirmation

```bash
# View before/after comparison
git diff HEAD~1

# Confirm all tests pass
pytest tests/ -v

# ✅ After all tests pass, ask user
"Code optimization completed, all tests passed.
  Optimization benefits: [performance improvement/code quality improvement]
  View changes: git diff
  Do you want to commit, or would you like to continue adjusting?"
```

### 6. Rollback Plan

If optimization causes problems:
```bash
# View recent commits
git log --oneline -5

# Rollback to before optimization
git reset --hard HEAD~1

# Or use revert (preserves history)
git revert HEAD
```

---

## Quick Cleanup Commands

```bash
#!/bin/bash
# One-click code cleanup and standards check

echo "🧹 Starting code cleanup..."

# Python projects
if [ -f "requirements.txt" ] || [ -f "pyproject.toml" ]; then
    echo "▶️ Cleaning Python code..."

    # Remove unused imports
    autoflake --remove-all-unused-imports \
              --ignore-init-module-imports \
              --in-place \
              --recursive .

    # Organize imports
    isort --profile black .

    # Format code
    black .

    # Detect dead code
    vulture . --min-confidence 80

    echo "✅ Python code cleanup complete"
fi

# JavaScript/TypeScript projects
if [ -f "package.json" ]; then
    echo "▶️ Cleaning JavaScript/TypeScript code..."

    # ESLint auto-fix
    eslint --fix .

    # Prettier formatting
    prettier --write .

    echo "✅ JavaScript code cleanup complete"
fi

# Go projects
if [ -f "go.mod" ]; then
    echo "▶️ Cleaning Go code..."

    # Format code
    go fmt ./...

    # Check and fix issues
    go fix ./...

    # Check unused imports, variables, etc.
    go vet ./...

    # Use goimports to organize imports
    if command -v goimports &> /dev/null; then
        goimports -w .
    fi

    echo "✅ Go code cleanup complete"
fi

# C projects
if [ -f "Makefile" ] || [ -f "CMakeLists.txt" ]; then
    echo "▶️ Cleaning C code..."

    # Use clang-format for formatting
    if command -v clang-format &> /dev/null; then
        find . -name "*.c" -o -name "*.h" | xargs clang-format -i
    fi

    # Check unused variables (requires clang-tidy)
    if command -v clang-tidy &> /dev/null; then
        find . -name "*.c" | xargs clang-tidy
    fi

    echo "✅ C code cleanup complete"
fi

# Java projects
if [ -f "pom.xml" ] || [ -f "build.gradle" ]; then
    echo "▶️ Cleaning Java code..."

    # Use Google Java Format
    if command -v java &> /dev/null; then
        # If google-java-format.jar exists
        if [ -f "google-java-format.jar" ]; then
            find . -name "*.java" | xargs java -jar google-java-format.jar --replace
        fi
    fi

    # Use Maven/Gradle cleanup
    if [ -f "pom.xml" ]; then
        mvn spotless:apply 2>/dev/null || echo "spotless plugin not installed"
    fi

    echo "✅ Java code cleanup complete"
fi

# Shell scripts
if find . -name "*.sh" -o -name "*.bash" | grep -q .; then
    echo "▶️ Cleaning Shell scripts..."

    # Use shfmt for formatting
    if command -v shfmt &> /dev/null; then
        find . -name "*.sh" -o -name "*.bash" | xargs shfmt -w -s
    fi

    # Use shellcheck for checking
    if command -v shellcheck &> /dev/null; then
        find . -name "*.sh" -o -name "*.bash" | xargs shellcheck
    fi

    echo "✅ Shell script cleanup complete"
fi

# YAML files
if find . -name "*.yml" -o -name "*.yaml" | grep -q .; then
    echo "▶️ Validating YAML files..."

    # Use yamllint for validation
    if command -v yamllint &> /dev/null; then
        find . -name "*.yml" -o -name "*.yaml" | xargs yamllint
    fi

    # Use prettier for formatting
    if command -v prettier &> /dev/null; then
        find . -name "*.yml" -o -name "*.yaml" | xargs prettier --write
    fi

    echo "✅ YAML file validation complete"
fi

echo "✨ Code cleanup complete!"
```

---

## Complete Optimization Example

### Example: User Login Function Optimization

```python
# ========================================
# ❌ Before: Problematic code
# ========================================
import os
import sys
import json
import time
import requests
import pandas as pd  # Unused
import numpy as np   # Unused

class UserService:
    def __init__(self):
        self.cache = {}  # Unused
        self.db = Database()

    def get_user(self, user_id):
        # TODO: Add cache
        print(f"DEBUG: Getting user {user_id}")  # Debug code
        user = self.db.query(User).filter_by(id=user_id).first()
        return user

    # def old_get_user(self, user_id):
    #     """Old implementation, deprecated"""
    #     return self.db.execute(f"SELECT * FROM users WHERE id = {user_id}")

    def create_user(self, name, email):
        # Validation
        if not name:
            return None
        if not email:
            return None

        # old code
        # user = User(name=name, email=email)
        # self.db.add(user)
        # self.db.commit()
        # return user

        user = User(name=name, email=email)
        self.db.add(user)
        self.db.commit()
        return user

# ========================================
# ✅ After: Best practices
# ========================================
from typing import Optional
import logging

logger = logging.getLogger(__name__)

class UserService:
    """User service"""

    def __init__(self, db: Database):
        """Initialize user service

        Args:
            db: Database connection
        """
        self.db = db

    def get_user(self, user_id: int) -> Optional[User]:
        """Get user

        Args:
            user_id: User ID

        Returns:
            User object, None if not exists
        """
        logger.debug(f"Query user: user_id={user_id}")
        return self.db.query(User).filter_by(id=user_id).first()

    def create_user(self, name: str, email: str) -> Optional[User]:
        """Create user

        Args:
            name: Username
            email: Email address

        Returns:
            Created user object, None on failure
        """
        # Input validation
        if not name or not email:
            logger.warning("User creation failed: missing required parameters")
            return None

        user = User(name=name, email=email)
        self.db.add(user)
        self.db.commit()

        logger.info(f"User created successfully: user_id={user.id}, email={email}")
        return user
```

**Optimization comparison**:

| Item | Before | After |
|------|--------|-------|
| Import statements | 9 (2 unused) | 2 (only needed) |
| Lines of code | 52 | 43 |
| Unused variables | 1 | 0 |
| Debug code | 1 print | Replaced with logger |
| Commented code | 3 places | 0 places |
| Docstrings | 0 | 3 complete docs |
| Type annotations | Partially missing | Complete type annotations |

---

## Example Conversation

### User requests comprehensive optimization

**User**:
```
Please help me comprehensively optimize this code

class DataProcessor:
    def __init__(self):
        self.data = []
        self.cache = {}

    def process(self, items):
        print(f"Processing {len(items)} items")
        for item in items:
            result = self.calculate(item)
            self.data.append(result)
        return self.data

    def calculate(self, item):
        total = 0
        for value in item['values']:
            total += value
        return total
```

**Assistant**:
```
## 🔍 Code Optimization Analysis

### First step: Code cleanup 🧹

**Issues found**:
- ✅ `self.cache = {}` defined but never used
- ✅ `print(f"Processing...")` debug code should be replaced with logging

### Second step: Call standards check 📏

Let me call the code standards check skill...
```
[Auto call /skill code-standards-checker]
```

### Third step: Optimization recommendations

**📖 Readability optimization**:
- Add type annotations
- Add docstrings
- Use sum() instead of loop

**🚀 Performance optimization**:
- Use list comprehension
- Consider using generators for large datasets

**📝 Logging optimization**:
- Replace print with logger
- Add critical node logging

### Optimized code:

```python
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class DataProcessor:
    """Data processor"""

    def __init__(self):
        """Initialize data processor"""
        self.data: List[float] = []

    def process(self, items: List[Dict[str, Any]]) -> List[float]:
        """Process data items

        Args:
            items: List of data items to process

        Returns:
            Processing result list
        """
        logger.info(f"Starting data processing: total={len(items)}")

        self.data = [
            self._calculate_item(item)
            for item in items
        ]

        logger.info(f"Data processing completed: count={len(self.data)}")
        return self.data

    def _calculate_item(self, item: Dict[str, Any]) -> float:
        """Calculate single data item

        Args:
            item: Data item

        Returns:
            Calculation result
        """
        return sum(item.get('values', []))
```

**Optimization benefits**:
- ✅ Removed unused cache
- ✅ Added complete type annotations
- ✅ Added docstrings
- ✅ Replaced print with logger
- ✅ Used list comprehension
- ✅ Used sum() instead of loop
- ✅ Private method uses _ prefix
```
