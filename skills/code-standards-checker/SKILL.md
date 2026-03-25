---
name: code-standards-checker
description: Code standards and best-practice checking workflow. Use when a user wants a style, maintainability, robustness, or language-specific standards review.
---

# Code Standards Checker

Checks code compliance with best practices based on general development standards, providing specific improvement recommendations.

## Use Cases

- Code standards checking
- Code quality assessment
- Best practices verification
- Code refactoring recommendations
- Beginner code learning

## Usage

### Method 1: Check Code Standards

```
Please check if the following Python code complies with standards:

[paste code]
```

### Method 2: Language-Specific Check

```
Please check the following [Python/C/JavaScript/TypeScript/Go/Java/Shell/YAML] code standards:

[paste code]
```

### Method 3: Dimension-Specific Check

```
Please check the code from the following dimensions:
- Performance
- Security
- Readability

Code: [paste code]
```

### Method 4: Code Comparison

```
Please compare the following two code snippets, which is better?

Code A: [code A]
Code B: [code B]
```

## Language Contract Check

Unless there is a clear product, localization, or repository-specific requirement, check for the following:

- Source-code comments should default to English.
- Log messages should default to English.
- Internal identifiers and developer-facing code text should remain in English.
- Chinese may be appropriate in assistant replies to users who are communicating in Chinese.
- Chinese inside code should usually be limited to intentionally localized or user-facing text.

## Check Dimensions

### General Dimensions

#### 1. Readability
- Clear naming
- Understandable logic
- Appropriate comments
- Clear structure
- Consistent engineering language in comments and code text

#### 2. Maintainability
- Follow DRY principle
- Follow single responsibility principle
- Reasonable complexity
- Easy to extend

#### 3. Robustness
- Complete error handling
- Boundary condition handling
- Sufficient input validation
- Correct exception handling
- Logging that is clear and consistent for developers

### Python-Specific Dimensions

#### 1. PEP 8 Compliance
- Correct indentation (4 spaces)
- Line length ≤ 88
- Standard naming
- Correct import order

#### 2. Type Annotations
- Functions have type annotations
- Accurate type annotations
- Use modern type hints

#### 3. Docstrings
- Functions have docstrings
- Complete docstrings (Args, Returns, Raises)
- Include examples

#### 4. Modern Python Features
- Can use dataclass
- Can use contextlib
- Can use async/await

### C Language-Specific Dimensions

#### 1. Naming Conventions
- Function naming: subsystem_verb_object
- Macro definitions: UPPER_CASE
- Structs: lowercase_with_underscores

#### 2. const Correctness
- Use const to protect data
- Correct pointer const usage

#### 3. Memory Management
- Check malloc return value
- Paired malloc/free usage
- Set to NULL after free

#### 4. Error Handling
- Check return values
- Use errno
- Clear error messages

### JavaScript/TypeScript-Specific Dimensions

#### 1. TypeScript Types
- Use type annotations
- Accurate types
- Use advanced types

#### 2. Async Handling
- Use async/await
- Avoid callback hell
- Complete error handling

#### 3. React Components (if applicable)
- Clear component structure
- Reasonable state usage
- Correct effect dependencies

### Go Language-Specific Dimensions

#### 1. Naming Conventions
- Package names: lowercase words, no underscores
- Exported names: Start with uppercase (PascalCase)
- Private names: Start with lowercase (camelCase)
- Interface names: -er suffix (Reader, Writer)

#### 2. Error Handling
- Check all error return values
- Avoid ignoring errors (use _ to explicitly ignore)
- Use errors.Wrap to add context
- Useful error messages

#### 3. Concurrency Safety
- Proper goroutine synchronization
- Correct channel usage
- Avoid data races
- Use context for cancellation

#### 4. Code Style
- Use gofmt formatting
- Follow Effective Go
- Avoid common Go pitfalls

### Java Language-Specific Dimensions

#### 1. Naming Conventions
- Class names: PascalCase (UserService)
- Method names: camelCase (getUserById)
- Constants: UPPER_SNAKE_CASE (MAX_COUNT)
- Package names: all lowercase, dot-separated (com.example.service)

#### 2. Code Structure
- Follow standard directory structure (src/main/java)
- Single class responsibility
- Correct access modifier usage
- Avoid circular dependencies

#### 3. Exception Handling
- Use specific exception types
- Avoid catching generic Exception
- Correct use of try-with-resources
- Useful exception messages

#### 4. Concurrency Safety
- Correct synchronized usage
- Use concurrent collections (ConcurrentHashMap)
- Avoid deadlocks
- Correct thread pool usage

#### 5. Java Best Practices
- Use Optional instead of null
- Use Stream API
- Correct enum usage
- Correct generic usage

### Shell Script-Specific Dimensions

#### 1. Code Standards
- Use set -euo pipefail
- Proper variable quoting ("${var}")
- Use [[ ]] instead of [ ]
- Use functions instead of duplicated code

#### 2. Error Handling
- Check command return values
- Have trap error handling
- Provide useful error messages
- Properly clean up temp files

#### 3. Portability
- Avoid bash-specific features (if POSIX compatibility needed)
- Proper path handling
- Check if commands exist
- Avoid hardcoded paths

#### 4. Security
- Avoid eval
- Proper variable quoting (avoid injection)
- Avoid setuid scripts
- Clean sensitive data

### YAML-Specific Dimensions

#### 1. Syntax Standards
- Consistent indentation (spaces, not tabs)
- Correct quote usage
- Avoid multi-line string pitfalls
- Correct anchor and alias usage

#### 2. Structure Standards
- Use kebab-case or snake_case for key names
- Avoid deep nesting (>3 levels)
- Add comments for complex configurations
- Group related configurations logically

#### 3. Best Practices
- Provide example configurations
- Use environment variables
- Validate configuration effectiveness
- Document all configuration items

#### 4. Security
- Avoid plaintext passwords (use key references)
- Limit file permissions (600)
- Avoid sensitive information in configurations
- Use configuration encryption

## Output Format

### Code Standards Check Report

```markdown
## Code Standards Check Report

### Language: Python
### Lines of Code: 25

### ✅ Compliant Aspects
1. Clear function naming (lowercase_with_underscores)
2. Appropriate comments
3. Correct exception handling structure

### ⚠️ Areas for Improvement

**🔴 Critical Issues (Must Fix)**

1. **Missing Type Annotations**
   - Location: Line 1
   - Issue: Function parameters and return value lack type annotations
   - Impact: Code readability and IDE support
   - Fix:
     ```python
     def process_data(data: list[str]) -> dict[str, int]:
         return {"count": len(data)}
     ```

2. **Missing Docstring**
   - Location: Line 1
   - Issue: Function has no docstring
   - Impact: Code maintainability
   - Fix:
     ```python
     def process_data(data: list[str]) -> dict[str, int]:
         """Process data and return statistics.

         Args:
             data: Input data list

         Returns:
             Statistics dictionary
         """
         return {"count": len(data)}
     ```

**🟡 Improvement Suggestions (Recommended)**

3. **Can Use More Modern Features**
   - Suggestion: Use type aliases for better readability
   - Example:
     ```python
     from typing import TypedDict

     class Stats(TypedDict):
         count: int

     def process_data(data: list[str]) -> Stats:
         return Stats(count=len(data))
     ```

### 📊 Standards Compliance Score

| Dimension | Score | Notes |
|-----------|-------|-------|
| Naming Standards | 8/10 | Clear naming, could be more specific |
| Type Annotations | 0/10 | Completely missing |
| Docstrings | 0/10 | Completely missing |
| Error Handling | 7/10 | Has error handling, could be more specific |
| Code Style | 9/10 | Basically PEP 8 compliant |
| **Total** | **24/50** | **Needs Improvement** |

### 🎯 Improvement Priority

1. **Immediate Fix** (affects code quality)
   - Add type annotations
   - Add docstrings

2. **Short-term Improvement** (enhance code quality)
   - Improve naming
   - Enhance error handling

3. **Long-term Optimization** (best practices)
   - Use modern Python features
   - Add type checking tools

### 💡 Learning Suggestions

Recommended reading of relevant standards documentation sections:
- [Python Code Standards - Type Annotations](#python-code-standards)
- [Python Code Standards - Docstrings](#python-code-standards)
- [General Principles - Code Readability](#general-principles)
```

## Code Comparison Mode

### Input
```
Please compare the following two Python code snippets:

Code A:
def process(data):
    result = []
    for i in data:
        result.append(i * 2)
    return result

Code B:
def double_values(numbers: list[int]) -> list[int]:
    """Multiply each value in the list by 2"""
    return [number * 2 for number in numbers]
```

### Output
```
## Code Comparison Analysis

### Code A Analysis
**Pros**:
- Correct functionality
- Simple logic

**Issues**:
- ❌ Unclear naming (data, result, i)
- ❌ Missing type annotations
- ❌ Missing docstring
- ❌ Uses append instead of list comprehension
- ❌ Variable name i doesn't express actual meaning

**Score**: 4/10

### Code B Analysis
**Pros**:
- ✅ Clear naming (double_values, numbers)
- ✅ Complete type annotations
- ✅ Has docstring
- ✅ Uses list comprehension (more Pythonic)
- ✅ Function name expresses intent

**Issues**:
- No significant issues

**Score**: 10/10

### 🎯 Conclusion
**Code B is better**, reasons:
1. Significantly improved readability
2. Has type annotations, better IDE support
3. Has docstring, easier to maintain
4. Uses list comprehension, more Pythonic
5. Naming expresses intent, code is self-documenting

### 📝 Improvement Suggestions
Refactor Code A to Code B's style to improve code quality.
```

## Performance Check Mode

### Input
```
Please check the following code for performance issues:

def find_users(users, orders):
    result = []
    for user in users:
        for order in orders:
            if user['id'] == order['user_id']:
                result.append({
                    'name': user['name'],
                    'email': user['email']
                })
    return result
```

### Output
```
## Performance Check Report

### 🔴 Critical Performance Issues

**Issue 1: O(n²) Algorithm Complexity**
- Location: Nested loop
- Impact: Performance degrades sharply as data grows
- Complexity: O(n * m), n=users count, m=orders count

**Solution**:
```python
def find_users(users: list[dict], orders: list[dict]) -> list[dict]:
    # O(n + m) complexity
    order_map = {order['user_id']: order for order in orders}
    result = []
    for user in users:
        if user['id'] in order_map:
            result.append({
                'name': user['name'],
                'email': user['email']
            })
    return result
```

**Performance Comparison**:
- Original: 1000 users * 1000 orders = 1,000,000 comparisons
- Optimized: 1000 + 1000 = 2000 operations
- Improvement: 500x

### 🟡 Performance Optimization Suggestions

1. **Consider Using Generators** (if data volume is large)
   ```python
   def find_users_gen(users, orders):
       order_map = {order['user_id']: order for order in orders}
       for user in users:
           if user['id'] in order_map:
               yield {
                   'name': user['name'],
                   'email': user['email']
               }
   ```

2. **Add Caching** (if frequently called)
   ```python
   from functools import lru_cache

   @lru_cache(maxsize=128)
   def find_users_cached(users_tuple, orders_tuple):
       # Convert to tuple for caching
       users = list(users_tuple)
       orders = list(orders_tuple)
       # ...
   ```

### 📊 Performance Score

| Metric | Current | Optimized | Improvement |
|--------|---------|-----------|-------------|
| Time Complexity | O(n²) | O(n) | 500x |
| Space Complexity | O(n) | O(n) | Same |
| Readability | 6/10 | 8/10 | +33% |
```

## Security Check Mode

### Input
```
Please check the following code for security issues:

def login(username, password):
    query = f"SELECT * FROM users WHERE name = '{username}' AND password = '{password}'"
    result = db.execute(query)
    return result
```

### Output
```
## Security Check Report

### 🔴 Critical Security Vulnerabilities

**Issue 1: SQL Injection Vulnerability**
- Risk Level: 🔴 Critical
- Location: Line 2
- Impact: Attackers can execute arbitrary SQL commands
- CWE: CWE-89

**Attack Example**:
```python
username = "admin' OR '1'='1"
# Generated SQL:
# SELECT * FROM users WHERE name = 'admin' OR '1'='1' AND password = '...'
# Result: Bypass password verification
```

**Fix**:
```python
def login(username: str, password: str) -> bool:
    # ✅ Use parameterized query
    query = "SELECT * FROM users WHERE name = ? AND password = ?"
    result = db.execute(query, (username, password))
    return result is not None
```

**Issue 2: Plaintext Password Storage**
- Risk Level: 🔴 Critical
- Location: Query logic
- Impact: Passwords exposed after database breach

**Fix**:
```python
import bcrypt

def hash_password(password: str) -> str:
    """Hash password"""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode(), salt)

def verify_password(password: str, hashed: str) -> bool:
    """Verify password"""
    return bcrypt.checkpw(password.encode(), hashed)

def login(username: str, password: str) -> bool:
    # ✅ Parameterized query + password hashing
    query = "SELECT password_hash FROM users WHERE name = ?"
    result = db.execute(query, (username,))
    if result:
        return verify_password(password, result['password_hash'])
    return False
```

### 🛡️ Security Best Practices

1. **Never trust user input**
2. **Use parameterized queries**
3. **Passwords must be hashed for storage**
4. **Use HTTPS for transmission**
5. **Implement rate limiting**

### 📊 Security Score

| Dimension | Current | Fixed | Tool |
|-----------|---------|-------|------|
| SQL Injection | 0/10 | 10/10 | Parameterized queries |
| Password Security | 0/10 | 10/10 | bcrypt |
| Input Validation | 2/10 | 8/10 | Validation logic |
| **Total** | **2/30** | **28/30** | - |

### 🔗 Related Standards Sections
- [Security Coding Standards - SQL Injection Protection](#security-coding-standards)
- [Security Coding Standards - Authentication Authorization](#security-coding-standards)
```

## Learning Mode

### Input
```
What's wrong with this code? How should it be improved?

[paste code]
```

### Output
```
## Code Analysis

### Issues Found
[list all issues]

### Improvement Plan
[provide complete improved code]

### Improvement Explanation
[explain each improvement point]

### Related Standards
[cite relevant standards documentation sections]

### Learning Suggestions
[recommend further learning content]
```

## Checklist Templates

### Python Code Checklist

```markdown
## Python Code Standards Checklist

### Basic Standards
- [ ] PEP 8 compliant
- [ ] 4-space indentation
- [ ] Line length ≤ 88 characters
- [ ] Naming follows standards

### Type Annotations
- [ ] All functions have type annotations
- [ ] Accurate parameter types
- [ ] Accurate return value types

### Documentation
- [ ] All functions have docstrings
- [ ] Docstrings include Args
- [ ] Docstrings include Returns
- [ ] Docstrings include Raises

### Error Handling
- [ ] Specific exception handling
- [ ] No bare except
- [ ] Clear error messages

### Modern Features
- [ ] Consider using dataclass
- [ ] Consider using contextlib
- [ ] Consider using type aliases
```

### JavaScript/TypeScript Checklist

```markdown
## TypeScript Code Standards Checklist

### Basic Standards
- [ ] ESLint compliant
- [ ] Prettier formatted
- [ ] Naming follows standards

### Type System
- [ ] Use type annotations
- [ ] Avoid any type
- [ ] Use interfaces for objects

### Async Handling
- [ ] Use async/await
- [ ] Complete error handling
- [ ] Avoid callback hell

### React (if applicable)
- [ ] Clear component structure
- [ ] Reasonable state usage
- [ ] Correct effect dependencies
```

### C Language Checklist

```markdown
## C Code Standards Checklist

### Naming Standards
- [ ] Function naming: subsystem_verb_object
- [ ] Macro definitions: UPPER_CASE
- [ ] Structs: lowercase_with_underscores
- [ ] Constants: UPPER_CASE

### Memory Management
- [ ] Check malloc return value
- [ ] Paired malloc/free usage
- [ ] Set to NULL after free
- [ ] Avoid memory leaks

### const Correctness
- [ ] Use const to protect unmodifiable data
- [ ] Correct pointer const usage
- [ ] Appropriate const on function parameters

### Error Handling
- [ ] Check all return values
- [ ] Use errno for error details
- [ ] Clear and useful error messages
- [ ] Proper resource cleanup on error paths

### Security
- [ ] Avoid buffer overflow
- [ ] Check array boundaries
- [ ] Use safe string functions (strncpy, snprintf)
- [ ] Validate input parameters

### Code Style
- [ ] Consistent indentation (4 spaces recommended)
- [ ] Consistent brace style
- [ ] One declaration per line
- [ ] Meaningful comments
```

### Go Language Checklist

```markdown
## Go Code Standards Checklist

### Naming Standards
- [ ] Package names: lowercase words, no underscores
- [ ] Exported names: Start with uppercase (PascalCase)
- [ ] Private names: Start with lowercase (camelCase)
- [ ] Interface names: -er suffix (Reader, Writer)

### Error Handling
- [ ] Check all error return values
- [ ] Avoid ignoring errors (use _ to explicitly ignore)
- [ ] Use errors.Wrap to add context
- [ ] Clear and useful error messages

### Concurrency Safety
- [ ] Proper goroutine synchronization
- [ ] Correct channel usage
- [ ] Avoid data races
- [ ] Use context for cancellation

### Code Style
- [ ] Use gofmt formatting
- [ ] Use go vet checking
- [ ] Follow Effective Go
- [ ] Avoid common Go pitfalls

### Structure Design
- [ ] Reasonable interface design (small and focused)
- [ ] Avoid unnecessary exports
- [ ] Use composition over inheritance
- [ ] Use defer for resource cleanup
```

### Java Language Checklist

```markdown
## Java Code Standards Checklist

### Naming Standards
- [ ] Class names: PascalCase
- [ ] Method names: camelCase
- [ ] Constants: UPPER_SNAKE_CASE
- [ ] Package names: all lowercase, dot-separated

### Code Structure
- [ ] Follow standard directory structure
- [ ] Single class responsibility
- [ ] Correct access modifier usage
- [ ] Avoid circular dependencies

### Exception Handling
- [ ] Use specific exception types
- [ ] Avoid catching generic Exception
- [ ] Use try-with-resources
- [ ] Clear exception messages

### Concurrency Safety
- [ ] Correct synchronized usage
- [ ] Use concurrent collections
- [ ] Avoid deadlocks
- [ ] Correct thread pool usage

### Best Practices
- [ ] Use Optional instead of null
- [ ] Use Stream API
- [ ] Correct enum usage
- [ ] Correct generic usage
```

### Shell Script Checklist

```markdown
## Shell Script Standards Checklist

### Code Standards
- [ ] Use set -euo pipefail
- [ ] Proper variable quoting ("${var}")
- [ ] Use [[ ]] instead of [ ]
- [ ] Use functions to avoid duplication

### Error Handling
- [ ] Check command return values
- [ ] Have trap error handling
- [ ] Provide useful error messages
- [ ] Properly clean up temp files

### Portability
- [ ] Avoid bash features (if POSIX needed)
- [ ] Proper path handling
- [ ] Check if commands exist
- [ ] Avoid hardcoded paths

### Security
- [ ] Avoid eval
- [ ] Proper variable quoting
- [ ] Avoid setuid scripts
- [ ] Clean sensitive data
```

### YAML Configuration Checklist

```markdown
## YAML Configuration Standards Checklist

### Syntax Standards
- [ ] Consistent indentation (spaces not tabs)
- [ ] Correct quote usage
- [ ] Avoid multi-line string pitfalls
- [ ] Correct anchor and alias usage

### Structure Standards
- [ ] Use kebab-case for key names
- [ ] Avoid deep nesting (>3 levels)
- [ ] Add necessary comments
- [ ] Group configurations logically

### Best Practices
- [ ] Provide example configurations
- [ ] Use environment variables
- [ ] Validate configuration effectiveness
- [ ] Document all configuration items

### Security
- [ ] Avoid plaintext passwords
- [ ] Limit file permissions (600)
- [ ] Avoid sensitive information
- [ ] Use configuration encryption
```

## Quick Reference

### Common Issues Quick Lookup

| Issue | Check Item | Standards Section |
|-------|------------|-------------------|
| Code hard to understand | Naming, comments, structure | General Principles |
| Poor performance | Algorithm complexity, query optimization | Performance Optimization Standards |
| Security vulnerabilities | Input validation, SQL injection | Security Coding Standards |
| Hard to maintain | DRY, single responsibility | General Principles |
| Type errors | Type annotations | Language-specific standards |

### Tool Recommendations

```bash
# Python
black .        # formatting
flake8 .       # lint
mypy .         # type checking

# JavaScript/TypeScript
npm run lint   # lint
npm run format # formatting
npm run type-check # type checking

# C
gcc -Wall -Wextra # enable all warnings
clang-format -i # formatting
```

## Auto-Fix Suggestions

### Python Auto-Fix
```bash
# Use black for auto-formatting
black .

# Use isort for auto-import sorting
isort .

# Use autoflake to auto-remove unused imports
autoflake --in-place --remove-all-unused-imports file.py
```

### TypeScript Auto-Fix
```bash
# ESLint auto-fix
npm run lint -- --fix

# Prettier auto-format
npm run format

# Type checking fix (some cases)
npm run type-check --fix
```

## Code Templates

### Python Function Template
```python
from typing import List, Dict, Optional

def function_name(
    param1: str,
    param2: int,
    optional_param: Optional[Dict[str, str]] = None,
) -> Dict[str, int]:
    """[Function description]

    Args:
        param1: [Parameter 1 description]
        param2: [Parameter 2 description]
        optional_param: [Optional parameter description]

    Returns:
        [Return value description]

    Raises:
        ValueError: [When to raise this exception]
        ConnectionError: [When to raise this exception]

    Examples:
        >>> function_name("test", 123)
        {'result': 'value'}
    """
    if optional_param is None:
        optional_param = {}

    # Implementation logic
    return {"result": param2}
```

### TypeScript Function Template
```typescript
interface FunctionResult {
    // Define return type
}

async function functionName(
    param1: string,
    param2: number
): Promise<FunctionResult> {
    /**
     * [Function description]
     * @param param1 - [Parameter 1 description]
     * @param param2 - [Parameter 2 description]
     * @returns [Return value description]
     * @throws {Error} [When to raise this exception]
     */
    try {
        // Implementation logic
        return {} as FunctionResult;
    } catch (error) {
        console.error('Function failed:', error);
        throw error;
    }
}
```

### C Function Template
```c
/**
 * @brief [Function description]
 * @param param1 [Parameter 1 description]
 * @param param2 [Parameter 2 description]
 * @return [Return value description]
 */
int function_name(const char *param1, int param2)
{
    // Parameter validation
    if (!param1) {
        errno = EINVAL;
        return -1;
    }

    // Implementation logic
    return 0;
}
```

## Learning Paths

### Python Advanced Path
```
1. Basic Syntax → PEP 8 Standards
2. Type System → typing module
3. Modern Features → dataclass, contextlib
4. Async Programming → asyncio
5. Performance Optimization → Performance analysis tools
```

### TypeScript Advanced Path
```
1. Basic Types → Interfaces and type aliases
2. Advanced Types → Utility Types
3. Generic Programming → Generic constraints
4. Type Narrowing → Type guards
5. React + TS → Component type best practices
```

### C Language Advanced Path
```
1. Basic Syntax → Naming conventions
2. Memory Management → malloc/free best practices
3. const Correctness → const usage
4. Advanced Pointers → Function pointers
5. Performance Optimization → Optimization techniques
```

## Common Error Patterns

### Python Error Patterns
```python
# ❌ Wrong 1: Mutable default argument
def append_item(item, items=[]):  # Same list used for every call
    items.append(item)
    return items

# ✅ Correct 1: Use None as default
def append_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

# ❌ Wrong 2: Modifying list during iteration
for item in items:
    if item['status'] == 'active':
        items.remove(item)  # Modifying list while iterating

# ✅ Correct 2: Create new list
items = [item for item in items if item['status'] != 'active']

# ❌ Wrong 3: Ignoring return value
result = subprocess.call(['ls', '-l'])  # Returns exit code, not output
print(result)  # Output: 0 or 1, not directory content

# ✅ Correct 3: Use subprocess.run
result = subprocess.run(['ls', '-l'], capture_output=True)
print(result.stdout.decode())
```

### TypeScript Error Patterns
```typescript
// ❌ Wrong 1: Using any
function process(data: any): any {
    return data.map((item: any) => item.value);
}

// ✅ Correct 1: Explicit types
interface DataItem {
    value: string;
}

function process(data: DataItem[]): string[] {
    return data.map(item => item.value);
}

// ❌ Wrong 2: Type assertion abuse
const user = data as User;  // Forced conversion, potentially unsafe

// ✅ Correct 2: Type guards
function isUser(data: any): data is User {
    return 'id' in data && 'name' in data;
}

if (isUser(data)) {
    const user = data;  // TypeScript knows this is User type
}
```

### C Language Error Patterns
```c
// ❌ Wrong 1: String comparison error
char *str1 = "hello";
if (str1 == "world") {  // Compares pointers, not content
    // ...
}

// ✅ Correct 1: Use strcmp
if (strcmp(str1, "world") == 0) {
    // ...
}

// ❌ Wrong 2: Forgetting to allocate string space
char *str;
strcpy(str, "hello");  // str has no allocated memory

// ✅ Correct 2: Use stack allocation or dynamic allocation
char str[100];
strcpy(str, "hello");

// Or
char *str = malloc(strlen("hello") + 1);
if (str) {
    strcpy(str, "hello");
    // ...
    free(str);
}

// ❌ Wrong 3: Returning local variable pointer
char* get_string() {
    char str[] = "hello";
    return str;  // Returns pointer to stack memory
}

// ✅ Correct 3: Use static allocation or dynamic allocation
char* get_string() {
    static char str[] = "hello";
    return str;  // Static storage, safe
}
```

## Quick Fix Checklist

### Python Quick Fixes
```markdown
## Quick Fix Checklist

### 1. Add Type Annotations
- [ ] Function parameters
- [ ] Function return values
- [ ] Variable declarations (complex types)

### 2. Add Docstrings
- [ ] Function description
- [ ] Args section
- [ ] Returns section
- [ ] Raises section (if exceptions)

### 3. Improve Naming
- [ ] Meaningful variable names
- [ ] Function names use verbs
- [ ] Constant names use uppercase

### 4. Exception Handling
- [ ] Specific exception types
- [ ] No bare except
- [ ] Appropriate logging

### 5. Code Style
- [ ] Run black formatting
- [ ] Run flake8 checking
- [ ] Run mypy type checking
```

### TypeScript Quick Fixes
```markdown
## Quick Fix Checklist

### 1. Type Definitions
- [ ] Use interface for objects
- [ ] Use type for union types
- [ ] Avoid using any

### 2. Async Handling
- [ ] Use async/await
- [ ] Complete error handling
- [ ] Avoid callback hell

### 3. Code Style
- [ ] Run ESLint
- [ ] Run Prettier
- [ ] Fix type errors
```

## Practical Tips

### Code Review Tips
1. **Look at big picture first**: Understand code structure and intent
2. **Then examine details**: Check specific implementation
3. **Focus on boundaries**: Check null values, exceptions, boundary conditions
4. **Consider performance**: Evaluate algorithm and query efficiency
5. **Check security**: Look for potential vulnerabilities

### Self-Review Tips
1. **Before code review**: Review it yourself first
2. **Run tools**: Auto-format, lint, type check
3. **Write tests**: Ensure adequate test coverage
4. **Read documentation**: Ensure compliance with project standards
5. **Seek feedback**: Proactively request peer review
