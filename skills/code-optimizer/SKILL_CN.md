# Code Optimizer - 多维度代码优化指南

全方位代码优化技能，涵盖性能、可读性、可维护性、安全性、日志、代码清理、规范符合性等8大维度，将代码从"能用"提升到"优雅"。

## 适用场景

- 代码需要全面优化
- 性能瓶颈分析和优化
- 代码可读性改进
- 技术债务清理
- 代码质量提升
- 安全漏洞修复
- 日志系统优化

## 使用方式

### 方式1：全面代码优化

```
请帮我全面优化这段代码，涵盖所有维度

[粘贴代码]
```

### 方式2：特定维度优化

```
请优化这段代码的 [性能/可读性/可维护性/安全性/日志]

[粘贴代码]
```

### 方式3：问题导向优化

```
这段代码运行太慢，请帮我优化性能
这段代码太难读懂，请帮我重构
这段代码有安全漏洞，请修复
```

### 方式4：代码体检

```
请给这段代码做个体检，告诉我有哪些可以优化的地方

[粘贴代码]
```

---

## 优化维度框架

```
代码优化
├── 🚀 性能优化
│   ├── 算法复杂度优化
│   ├── 数据结构选择
│   ├── 缓存策略
│   ├── 并发/异步
│   └── 数据库优化
│
├── 📖 可读性优化
│   ├── 命名优化
│   ├── 函数拆分
│   ├── 代码去重
│   ├── 注释优化
│   └── 结构优化
│
├── 🔧 可维护性优化
│   ├── 解耦与抽象
│   ├── 单一职责
│   ├── 依赖注入
│   ├── 配置管理
│   └── 魔法数字消除
│
├── 🛡️ 安全性优化
│   ├── 注入防护
│   ├── 敏感数据保护
│   ├── 输入验证
│   └── 权限控制
│
├── ✨ 代码质量
│   ├── 类型安全
│   ├── 错误处理
│   ├── 资源管理
│   └── 日志优化
│
├── 📝 日志优化
│   ├── 日志级别合理性
│   ├── 关键点日志覆盖
│   ├── 日志量控制
│   └── 敏感信息脱敏
│
├── 🧹 代码清理
│   ├── 无用代码检测
│   ├── 死代码识别
│   ├── 注释代码清理
│   ├── 未使用导入清理
│   └── 调试代码清理
│
└── 📏 规范符合性
    ├── 代码规范检查
    ├── Lint规则验证
    ├── 格式化检查
    └── 自动化修复
```

---

## 优化模式详解

### 🚀 性能优化模式

#### 模式1：算法复杂度优化

**问题：O(n²) 嵌套循环**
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

**优化：O(n) 使用集合**
```python
# ✅ Optimized: O(n)
def find_common_items(list1: list, list2: list) -> list:
    """Find common elements between two lists"""
    return list(set(list1) & set(list2))
```

**收益**：时间复杂度从 O(n²) 降至 O(n)，1000个元素时快约1000倍

---

#### 模式2：惰性求值

**问题：一次性加载所有数据到内存**
```python
# ❌ Before: 全部加载
def process_large_file(filename: str):
    with open(filename) as f:
        lines = f.readlines()  # Load all
    results = [process(line) for line in lines]
    return results
```

**优化：逐行处理**
```python
# ✅ Optimized: Lazy processing
def process_large_file(filename: str):
    """Process large file line by line to save memory"""
    with open(filename) as f:
        for line in f:
            yield process(line)
```

**收益**：内存占用从 O(n) 降至 O(1)，可处理GB级文件

---

#### 模式3：缓存优化

**问题：重复计算**
```python
# ❌ Before: 重复计算
def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# fibonacci(40) 需要计算数亿次
```

**优化：记忆化缓存**
```python
# ✅ Optimized: Use memoization
from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci(n: int) -> int:
    """Calculate Fibonacci sequence (with cache)"""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# fibonacci(40) 瞬间完成
```

**收益**：时间复杂度从 O(2ⁿ) 降至 O(n)

---

### 📖 可读性优化模式

#### 模式1：命名优化

**问题：变量名模糊**
```python
# ❌ Before: 模糊命名
def d(x, y, z):
    return x * y * (1 - z/100)
```

**优化：清晰命名**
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

#### 模式2：提取函数

**问题：长函数（50+ 行）**
```python
# ❌ Before: 长函数
def process_order(order):
    # 20行验证
    # 20行处理
    # 10行通知
```

**优化：拆分函数**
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

#### 模式3：早返回

**问题：深层嵌套**
```python
# ❌ Before: 4层嵌套
def process(user):
    if user:
        if user.is_active:
            if user.has_permission:
                # Main logic
                return result
    return None
```

**优化：扁平结构**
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

### 🧹 代码清理模式

#### 模式1：删除未使用的导入

**问题：大量未使用的导入**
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

**优化：只导入需要的**
```python
# ✅ Optimized
def process_data(data: list) -> int:
    """Process data and return count"""
    return len(data)
```

**自动清理工具**：
```bash
# Python
autoflake --remove-all-unused-imports --in-place file.py
isort --remove-all-unused-imports file.py

# JavaScript
eslint --fix file.js
```

---

#### 模式2：清理注释代码

**问题：保留大量注释代码**
```python
# ❌ Before
def calculate_total(items):
    # total = 0
    # for item in items:
    #     total += item.price
    # return total

    return sum(item.price for item in items)
```

**优化：删除注释代码**
```python
# ✅ Optimized
def calculate_total(items: list[Item]) -> float:
    """Calculate total price"""
    return sum(item.price for item in items)

# Old code can be found in Git history, no need to keep commented code
```

---

#### 模式3：清理调试代码

**问题：遗留调试语句**
```python
# ❌ Before
def process_order(order):
    print(f"DEBUG: order = {order}")
    result = calculate(order)
    print(f"DEBUG: result = {result}")
    return result
```

**优化：使用日志**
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

#### 死代码检测

**使用工具检测死代码**：
```bash
# Python：vulture
pip install vulture
vulture mycode.py --min-confidence 80

# 输出示例：
# mycode.py:10: unused function 'deprecated_method' (100%)
# mycode.py:25: unused variable 'unused_var' (60%)

# JavaScript：unimported
npm install -g unimported
unimported include "*.js" --exclude "node_modules/**"
```

---

### 📏 规范符合性优化

#### 模式1：集成代码规范检查

**优化流程**：
```
代码优化请求
    ↓
┌─────────────────┐
│ 1. 代码清理     │ → 删除无用代码、未使用导入
└────────┬────────┘
         ↓
┌─────────────────┐
│ 2. 调用规范检查 │ → /skill code-standards-checker
└────────┬────────┘
         ↓
┌─────────────────┐
│ 3. 自动修复     │ → 应用自动修复建议
└────────┬────────┘
         ↓
┌─────────────────┐
│ 4. 手动审查     │ → 处理无法自动修复的问题
└─────────────────┘
```

---

### 📝 日志优化模式

#### 原则1：关键路径必须有日志

```python
# ❌ 不好：关键操作无日志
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

#### 原则2：日志量控制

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

#### 原则3：敏感信息脱敏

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

### 🛡️ 安全性优化模式

#### 模式1：SQL注入防护

```python
# ❌ 不好：字符串拼接
query = f"SELECT * FROM users WHERE name = '{user_input}'"
cursor.execute(query)

# ✅ 好：参数化查询
query = "SELECT * FROM users WHERE name = %s"
cursor.execute(query, (user_input,))
```

---

#### 模式2：敏感数据保护

```python
# ❌ 不好：日志明文密码
logger.info(f"User login: {username}, password={password}")

# ✅ 好：脱敏处理
logger.info(f"User login: {username}, password={'*' * len(password)}")
```

---

### 🔧 可维护性优化模式

#### 模式1：依赖注入

```python
# ❌ 不好：硬编码依赖
class UserService:
    def __init__(self):
        self.db = Database()  # 硬编码

# ✅ 好：依赖注入
class UserService:
    def __init__(self, db: Database):
        self.db = db  # 外部注入
```

---

#### 模式2：策略模式

```python
# ❌ 不好：if-else 分支
def calculate_price(order, customer_type):
    if customer_type == "vip":
        return order.total * 0.8
    elif customer_type == "regular":
        return order.total * 0.95
    else:
        return order.total

# ✅ 好：策略模式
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

### 🚀 C语言性能优化模式

#### 模式1：避免不必要的内存分配

**问题：频繁分配内存**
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

#### 模式2：循环优化

**问题：循环中重复计算**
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

#### 模式3：内存对齐优化

**问题：频繁访问的结构体未对齐**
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

### 🚀 Go语言性能优化模式

#### 模式1：避免不必要的内存分配

**问题：循环中频繁分配**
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

#### 模式2：使用strings.Builder拼接字符串

**问题：使用+拼接字符串**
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

#### 模式3：并发优化

**问题：串行处理**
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

### 🚀 JavaScript性能优化模式

#### 模式1：避免DOM操作

**问题：循环中频繁操作DOM**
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

#### 模式2：使用事件委托

**问题：为每个元素绑定事件**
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

#### 模式3：防抖和节流

**问题：频繁触发的事件**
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

### 🚀 Java性能优化模式

#### 模式1：使用StringBuilder拼接字符串

**问题：循环中使用+拼接**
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

#### 模式2：避免装箱拆箱

**问题：使用包装类型**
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

#### 模式3：使用Stream API优化

**问题：命令式循环**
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

### 🔧 Shell脚本优化模式

#### 模式1：避免子进程创建

**问题：频繁创建子进程**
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

#### 模式2：避免使用cat

**问题：不必要的cat**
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

#### 模式3：批量处理

**问题：逐行处理慢**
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

### 📋 YAML配置优化模式

#### 模式1：避免深层嵌套

**问题：嵌套过深**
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

#### 模式2：使用锚点和别名

**问题：重复配置**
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

#### 模式3：环境变量分离

**问题：硬编码配置**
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

## 代码优化检查清单

### 🧹 代码清理
- [ ] **删除未使用的导入**
  - [ ] Python: `autoflake --remove-all-unused-imports`
  - [ ] JavaScript: `eslint --fix`
- [ ] **删除死代码**
  - [ ] 未被调用的函数/方法
  - [ ] 未被使用的变量/常量
  - [ ] 已废弃的功能
- [ ] **清理注释代码**
  - [ ] 大段注释的代码（Git有历史记录）
- [ ] **清理调试代码**
  - [ ] `print()` 调试语句
  - [ ] `console.log()` 调试语句
- [ ] **清理空实现**
  - [ ] 空函数或只有 `pass` 的函数

### 📏 规范符合性
- [ ] **调用代码规范检查技能**
  - [ ] `/skill code-standards-checker`
- [ ] **代码格式化**
  - [ ] Python: `black .`
  - [ ] JavaScript: `prettier --write .`
- [ ] **Lint检查**
  - [ ] Python: `flake8 .` / `pylint .`
  - [ ] JavaScript: `eslint .`
- [ ] **类型检查**
  - [ ] Python: `mypy .`
  - [ ] TypeScript: `tsc --noEmit`

### 性能维度
- [ ] 算法复杂度是否合理（避免O(n²)以上）
- [ ] 是否可以利用缓存
- [ ] 数据库查询是否优化（N+1问题）
- [ ] 大数据集是否使用惰性求值

### 可读性维度
- [ ] 变量/函数名是否清晰
- [ ] 函数是否过长（< 50行）
- [ ] 是否有重复代码
- [ ] 嵌套层级是否过深（< 3层）
- [ ] 注释是否解释了"为什么"而非"是什么"
- [ ] 函数是否有完整的文档字符串

### 日志优化
- [ ] 关键业务节点有 info 日志
- [ ] 无过多无意义的 info 日志
- [ ] 错误有 error 日志
- [ ] 日志中敏感信息已脱敏
- [ ] 日志级别使用合理

### 安全性维度
- [ ] 输入是否验证
- [ ] 敏感数据是否保护
- [ ] SQL/命令注入防护
- [ ] 权限是否检查

---

## 优化后测试验证流程

**重要**：代码优化后必须经过完整测试验证，确保优化没有破坏原有功能。

### 1. 自动化测试

```bash
# 运行完整测试套件
pytest tests/ -v

# 检查测试覆盖率
pytest --cov=. --cov-report=term-missing

# 确保覆盖率不降低
pytest --cov=. --cov-fail-under=80
```

### 2. 性能验证

```bash
# 如果优化涉及性能，进行基准测试
python -m pytest tests/test_performance.py -v

# 或使用自定义基准测试
python benchmark/benchmark_optimized_code.py
```

### 3. 代码质量验证

```bash
# 格式化检查
black . --check

# Lint检查
flake8 . --max-line-length=100

# 类型检查
mypy .
```

### 4. 手动功能验证

- [ ] 核心功能正常工作
- [ ] 边界条件测试通过
- [ ] 错误处理正确
- [ ] 优化后的性能确实提升

### 5. 提交前确认

```bash
# 查看优化前后的对比
git diff HEAD~1

# 确认所有测试通过
pytest tests/ -v

# ✅ After all tests pass, ask user
"Code optimization completed, all tests passed.
  Optimization benefits: [performance improvement/code quality improvement]
  View changes: git diff
  Do you want to commit, or would you like to continue adjusting?"
```

### 6. 回滚预案

如果优化导致问题：
```bash
# 查看最近的提交
git log --oneline -5

# 回滚到优化前
git reset --hard HEAD~1

# 或者使用 revert（保留历史）
git revert HEAD
```

---

## 快速清理命令

```bash
#!/bin/bash
# 一键代码清理和规范检查

echo "🧹 开始代码清理..."

# Python 项目
if [ -f "requirements.txt" ] || [ -f "pyproject.toml" ]; then
    echo "▶️ 清理 Python 代码..."

    # 删除未使用的导入
    autoflake --remove-all-unused-imports \
              --ignore-init-module-imports \
              --in-place \
              --recursive .

    # 整理导入
    isort --profile black .

    # 格式化代码
    black .

    # 检测死代码
    vulture . --min-confidence 80

    echo "✅ Python 代码清理完成"
fi

# JavaScript/TypeScript 项目
if [ -f "package.json" ]; then
    echo "▶️ 清理 JavaScript/TypeScript 代码..."

    # ESLint 自动修复
    eslint --fix .

    # Prettier 格式化
    prettier --write .

    echo "✅ JavaScript 代码清理完成"
fi

# Go 项目
if [ -f "go.mod" ]; then
    echo "▶️ 清理 Go 代码..."

    # 格式化代码
    go fmt ./...

    # 检查并修复问题
    go fix ./...

    # 检查未使用的导入、变量等
    go vet ./...

    # 使用 goimports 整理导入
    if command -v goimports &> /dev/null; then
        goimports -w .
    fi

    echo "✅ Go 代码清理完成"
fi

# C 项目
if [ -f "Makefile" ] || [ -f "CMakeLists.txt" ]; then
    echo "▶️ 清理 C 代码..."

    # 使用 clang-format 格式化
    if command -v clang-format &> /dev/null; then
        find . -name "*.c" -o -name "*.h" | xargs clang-format -i
    fi

    # 检查未使用的变量（需要 clang-tidy）
    if command -v clang-tidy &> /dev/null; then
        find . -name "*.c" | xargs clang-tidy
    fi

    echo "✅ C 代码清理完成"
fi

# Java 项目
if [ -f "pom.xml" ] || [ -f "build.gradle" ]; then
    echo "▶️ 清理 Java 代码..."

    # 使用 Google Java Format
    if command -v java &> /dev/null; then
        # 如果有 google-java-format.jar
        if [ -f "google-java-format.jar" ]; then
            find . -name "*.java" | xargs java -jar google-java-format.jar --replace
        fi
    fi

    # 使用 Maven/Gradle 清理
    if [ -f "pom.xml" ]; then
        mvn spotless:apply 2>/dev/null || echo "未安装spotless插件"
    fi

    echo "✅ Java 代码清理完成"
fi

# Shell 脚本
if find . -name "*.sh" -o -name "*.bash" | grep -q .; then
    echo "▶️ 清理 Shell 脚本..."

    # 使用 shfmt 格式化
    if command -v shfmt &> /dev/null; then
        find . -name "*.sh" -o -name "*.bash" | xargs shfmt -w -s
    fi

    # 使用 shellcheck 检查
    if command -v shellcheck &> /dev/null; then
        find . -name "*.sh" -o -name "*.bash" | xargs shellcheck
    fi

    echo "✅ Shell 脚本清理完成"
fi

# YAML 文件
if find . -name "*.yml" -o -name "*.yaml" | grep -q .; then
    echo "▶️ 验证 YAML 文件..."

    # 使用 yamllint 验证
    if command -v yamllint &> /dev/null; then
        find . -name "*.yml" -o -name "*.yaml" | xargs yamllint
    fi

    # 使用 prettier 格式化
    if command -v prettier &> /dev/null; then
        find . -name "*.yml" -o -name "*.yaml" | xargs prettier --write
    fi

    echo "✅ YAML 文件验证完成"
fi

echo "✨ 代码清理完成！"
```

---

## 完整优化示例

### 示例：用户登录功能优化

```python
# ========================================
# ❌ Before: 问题代码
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
        # TODO: 添加缓存
        print(f"DEBUG: Getting user {user_id}")  # 调试代码
        user = self.db.query(User).filter_by(id=user_id).first()
        return user

    # def old_get_user(self, user_id):
    #     """旧实现，已废弃"""
    #     return self.db.execute(f"SELECT * FROM users WHERE id = {user_id}")

    def create_user(self, name, email):
        # 验证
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
# ✅ After: 最佳实践
# ========================================
from typing import Optional
import logging

logger = logging.getLogger(__name__)

class UserService:
    """用户服务"""

    def __init__(self, db: Database):
        """初始化用户服务

        Args:
            db: 数据库连接
        """
        self.db = db

    def get_user(self, user_id: int) -> Optional[User]:
        """获取用户

        Args:
            user_id: 用户ID

        Returns:
            用户对象，不存在返回None
        """
        logger.debug(f"查询用户: user_id={user_id}")
        return self.db.query(User).filter_by(id=user_id).first()

    def create_user(self, name: str, email: str) -> Optional[User]:
        """创建用户

        Args:
            name: 用户名
            email: 邮箱地址

        Returns:
            创建的用户对象，失败返回None
        """
        # 输入验证
        if not name or not email:
            logger.warning("创建用户失败: 缺少必要参数")
            return None

        user = User(name=name, email=email)
        self.db.add(user)
        self.db.commit()

        logger.info(f"用户创建成功: user_id={user.id}, email={email}")
        return user
```

**优化对比**：

| 项目 | 优化前 | 优化后 |
|------|--------|--------|
| 导入语句 | 9个（2个未使用） | 2个（仅需要的） |
| 代码行数 | 52行 | 43行 |
| 未使用变量 | 1个 | 0个 |
| 调试代码 | 1处print | 替换为logger |
| 注释代码 | 3处 | 0处 |
| 文档字符串 | 0个 | 3个完整文档 |
| 类型注解 | 部分缺失 | 完整类型注解 |

---

## 示例对话

### 用户请求全面优化

**用户**：
```
请帮我全面优化这段代码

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

**助手**：
```
## 🔍 代码优化分析

### 第一步：代码清理 🧹

**发现的问题**：
- ✅ `self.cache = {}` 定义但从未使用
- ✅ `print(f"Processing...")` 调试代码应替换为日志

### 第二步：调用规范检查 📏

让我调用代码规范检查技能...
```
[自动调用 /skill code-standards-checker]
```

### 第三步：优化建议

**📖 可读性优化**：
- 添加类型注解
- 添加文档字符串
- 使用 sum() 替代循环

**🚀 性能优化**：
- 使用列表推导式
- 考虑使用生成器处理大数据集

**📝 日志优化**：
- print 替换为 logger
- 添加关键节点日志

### 优化后的代码：

```python
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class DataProcessor:
    """数据处理器"""

    def __init__(self):
        """初始化数据处理器"""
        self.data: List[float] = []

    def process(self, items: List[Dict[str, Any]]) -> List[float]:
        """处理数据项

        Args:
            items: 待处理的数据项列表

        Returns:
            处理结果列表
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

**优化收益**：
- ✅ 删除未使用的 cache
- ✅ 添加完整类型注解
- ✅ 添加文档字符串
- ✅ print 替换为 logger
- ✅ 使用列表推导式
- ✅ 使用 sum() 替代循环
- ✅ 私有方法使用 _ 前缀
```
