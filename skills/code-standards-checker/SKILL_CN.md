# Code Standards Checker

基于通用开发规范，检查代码是否符合最佳实践，提供具体的改进建议。

## 适用场景

- 代码规范检查
- 代码质量评估
- 最佳实践验证
- 代码重构建议
- 新手代码学习

## 使用方式

### 方式1：检查代码规范

```
请检查以下Python代码是否符合规范：

[粘贴代码]
```

### 方式2：特定语言检查

```
请检查以下[Python/C/JavaScript/TypeScript/Go/Java/Shell/YAML]代码的规范：

[粘贴代码]
```

### 方式3：特定维度检查

```
请从以下维度检查代码：
- 性能
- 安全性
- 可读性

代码：[粘贴代码]
```

### 方式4：代码对比

```
请对比以下两段代码，哪个更好？

代码A：[代码A]
代码B：[代码B]
```

## Check维度

### 通用维度

#### 1. 可读性
- 命名是否清晰
- 逻辑是否易懂
- 注释是否恰当
- 结构是否清晰

#### 2. 可维护性
- 是否遵循DRY原则
- 是否遵循单一职责原则
- 复杂度是否合理
- 是否容易扩展

#### 3. 健壮性
- 错误处理是否完善
- 边界条件是否处理
- 输入验证是否充分
- 异常处理是否正确

### Python特定维度

#### 1. PEP 8符合性
- 缩进是否正确（4空格）
- 行长度是否≤88
- 命名是否规范
- 导入顺序是否正确

#### 2. 类型注解
- 函数是否有类型注解
- 类型注解是否准确
- 是否使用现代类型提示

#### 3. 文档字符串
- 函数是否有docstring
- docstring是否完整（Args, Returns, Raises）
- 是否有示例

#### 4. 现代Python特性
- 是否可以使用dataclass
- 是否可以使用contextlib
- 是否可以使用async/await

### C语言特定维度

#### 1. 命名约定
- 函数命名：subsystem_verb_object
- 宏定义：UPPER_CASE
- 结构体：lowercase_with_underscores

#### 2. const正确性
- 是否使用const保护数据
- 指针const使用是否正确

#### 3. 内存管理
- 是否检查malloc返回值
- 是否成对使用malloc/free
- 释放后是否置NULL

#### 4. 错误处理
- 是否检查返回值
- 是否使用errno
- 错误消息是否清晰

### JavaScript/TypeScript特定维度

#### 1. TypeScript类型
- 是否使用类型注解
- 类型是否准确
- 是否使用高级类型

#### 2. 异步处理
- 是否使用async/await
- 是否避免回调地狱
- 错误处理是否完善

#### 3. React组件（如适用）
- 组件结构是否清晰
- State使用是否合理
- Effects依赖是否正确

### Go语言特定维度

#### 1. 命名约定
- 包名：小写单词，不使用下划线
- 导出名称：大写字母开头（PascalCase）
- 私有名称：小写字母开头（camelCase）
- 接口名：-er 后缀（如 Reader, Writer）

#### 2. 错误处理
- 是否检查所有error返回值
- 是否避免忽略error（使用 _ 明确忽略）
- 是否使用errors.Wrap添加上下文
- 错误消息是否有用

#### 3. 并发安全
- goroutine 是否正确同步
- channel 使用是否正确
- 是否避免数据竞争
- 是否使用context进行取消

#### 4. 代码风格
- 是否使用gofmt格式化
- 是否遵循Effective Go
- 是否避免常见Go陷阱

### Java语言特定维度

#### 1. 命名约定
- 类名：PascalCase（如 UserService）
- 方法名：camelCase（如 getUserById）
- 常量：UPPER_SNAKE_CASE（如 MAX_COUNT）
- 包名：全小写，点分隔（如 com.example.service）

#### 2. 代码结构
- 是否遵循标准目录结构（src/main/java）
- 类职责是否单一
- 是否正确使用访问修饰符
- 是否避免循环依赖

#### 3. 异常处理
- 是否使用具体异常类型
- 是否避免捕获通用Exception
- 是否正确使用try-with-resources
- 异常消息是否有用

#### 4. 并发安全
- 是否正确使用synchronized
- 是否使用并发集合（ConcurrentHashMap）
- 是否避免死锁
- 是否正确使用线程池

#### 5. Java最佳实践
- 是否使用Optional替代null
- 是否使用Stream API
- 是否正确使用枚举
- 是否正确使用泛型

### Shell脚本特定维度

#### 1. 代码规范
- 是否使用set -euo pipefail
- 是否正确引用变量（"${var}"）
- 是否使用[[ ]]而非[ ]
- 是否使用函数而非重复代码

#### 2. 错误处理
- 是否检查命令返回值
- 是否有trap错误处理
- 是否提供有用的错误消息
- 是否正确清理临时文件

#### 3. 可移植性
- 是否避免bash特定特性（如需POSIX兼容）
- 是否正确处理路径
- 是否检查命令是否存在
- 是否避免硬编码路径

#### 4. 安全性
- 是否避免eval
- 是否正确引用变量（避免注入）
- 是否避免setuid脚本
- 是否清理敏感数据

### YAML特定维度

#### 1. 语法规范
- 缩进是否一致（使用空格，不用Tab）
- 是否正确使用引号
- 是否避免多行字符串的陷阱
- 是否正确使用锚点和别名

#### 2. 结构规范
- 键名是否使用kebab-case或snake_case
- 是否避免深层嵌套（>3层）
- 是否添加注释说明复杂配置
- 是否合理分组相关配置

#### 3. 最佳实践
- 是否提供示例配置
- 是否使用环境变量
- 是否验证配置有效性
- 是否文档化所有配置项

#### 4. 安全性
- 是否避免明文密码（使用密钥引用）
- 是否限制文件权限（600）
- 是否避免配置中的敏感信息
- 是否使用配置加密

## 输出格式

### 代码规范检查报告

```markdown
## 代码规范检查报告

### 语言：Python
### 代码行数：25行

### ✅ 符合规范的方面
1. 函数命名清晰（lowercase_with_underscores）
2. 有适当的注释
3. 异常处理结构正确

### ⚠️ 需要改进的方面

**🔴 严重问题（必须修复）**

1. **缺少类型注解**
   - 位置：第1行
   - 问题：函数参数和返回值没有类型注解
   - 影响：代码可读性和IDE支持
   - 修复：
     ```python
     def process_data(data: list[str]) -> dict[str, int]:
         return {"count": len(data)}
     ```

2. **缺少文档字符串**
   - 位置：第1行
   - 问题：函数没有docstring
   - 影响：代码可维护性
   - 修复：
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

**🟡 改进建议（建议修复）**

3. **可以使用更现代的特性**
   - 建议：使用type别名提高可读性
   - 示例：
     ```python
     from typing import TypedDict

     class Stats(TypedDict):
         count: int

     def process_data(data: list[str]) -> Stats:
         return Stats(count=len(data))
     ```

### 📊 规范符合度评分

| 维度 | 得分 | 说明 |
|------|------|------|
| 命名规范 | 8/10 | 命名清晰，但可以更具体 |
| 类型注解 | 0/10 | 完全缺失 |
| 文档字符串 | 0/10 | 完全缺失 |
| 错误处理 | 7/10 | 有错误处理，但可以更具体 |
| 代码风格 | 9/10 | 基本符合PEP 8 |
| **总分** | **24/50** | **需要改进** |

### 🎯 改进优先级

1. **立即修复**（影响代码质量）
   - 添加类型注解
   - 添加文档字符串

2. **短期改进**（提升代码质量）
   - 改进命名
   - 完善错误处理

3. **长期优化**（最佳实践）
   - 使用现代Python特性
   - 添加类型检查工具

### 💡 学习建议

建议阅读规范文档的相关章节：
- [Python代码规范 - 类型注解](#python代码规范)
- [Python代码规范 - 文档字符串](#python代码规范)
- [通用原则 - 代码可读性](#通用原则)
```

## 代码对比模式

### 输入
```
请对比以下两段Python代码：

代码A：
def process(data):
    result = []
    for i in data:
        result.append(i * 2)
    return result

代码B：
def double_values(numbers: list[int]) -> list[int]:
    """将列表中的每个值乘以2"""
    return [number * 2 for number in numbers]
```

### 输出
```
## 代码对比分析

### 代码A分析
**优点**：
- 功能正确
- 逻辑简单

**问题**：
- ❌ 命名不清晰（data、result、i）
- ❌ 缺少类型注解
- ❌ 缺少文档字符串
- ❌ 使用append而不是列表推导式
- ❌ 变量名i不能表达实际含义

**评分**：4/10

### 代码B分析
**优点**：
- ✅ 命名清晰（double_values, numbers）
- ✅ 有完整的类型注解
- ✅ 有文档字符串
- ✅ 使用列表推导式（更Pythonic）
- ✅ 函数名表达意图

**问题**：
- 无明显问题

**评分**：10/10

### 🎯 结论
**代码B更好**，原因：
1. 可读性大幅提升
2. 有类型注解，IDE支持更好
3. 有文档字符串，易于维护
4. 使用列表推导式，更符合Python习惯
5. 命名表达意图，代码即文档

### 📝 改进建议
将代码A重构为代码B的风格，提升代码质量。
```

## 性能检查模式

### 输入
```
请检查以下代码的性能问题：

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

### 输出
```
## 性能检查报告

### 🔴 严重性能问题

**问题1：O(n²)算法复杂度**
- 位置：嵌套循环
- 影响：随着数据量增长，性能急剧下降
- 复杂度：O(n * m)，n=users数量，m=orders数量

**解决方案**：
```python
def find_users(users: list[dict], orders: list[dict]) -> list[dict]:
    # O(n + m) 复杂度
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

**性能对比**：
- 原代码：1000 users * 1000 orders = 1,000,000次比较
- 优化后：1000 + 1000 = 2000次操作
- 提升：500倍

### 🟡 性能优化建议

1. **考虑使用生成器**（如果数据量大）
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

2. **添加缓存**（如果频繁调用）
   ```python
   from functools import lru_cache

   @lru_cache(maxsize=128)
   def find_users_cached(users_tuple, orders_tuple):
       # 转换为tuple后可以缓存
       users = list(users_tuple)
       orders = list(orders_tuple)
       # ...
   ```

### 📊 性能评分

| 指标 | 当前 | 优化后 | 提升 |
|------|------|--------|------|
| 时间复杂度 | O(n²) | O(n) | 500x |
| 空间复杂度 | O(n) | O(n) | 相同 |
| 可读性 | 6/10 | 8/10 | +33% |
```

## 安全检查模式

### 输入
```
请检查以下代码的安全问题：

def login(username, password):
    query = f"SELECT * FROM users WHERE name = '{username}' AND password = '{password}'"
    result = db.execute(query)
    return result
```

### 输出
```
## 安全检查报告

### 🔴 严重安全漏洞

**问题1：SQL注入漏洞**
- 风险等级：🔴 严重
- 位置：第2行
- 影响：攻击者可以执行任意SQL命令
- CWE：CWE-89

**攻击示例**：
```python
username = "admin' OR '1'='1"
# 生成的SQL：
# SELECT * FROM users WHERE name = 'admin' OR '1'='1' AND password = '...'
# 结果：绕过密码验证
```

**修复方案**：
```python
def login(username: str, password: str) -> bool:
    # ✅ 使用参数化查询
    query = "SELECT * FROM users WHERE name = ? AND password = ?"
    result = db.execute(query, (username, password))
    return result is not None
```

**问题2：密码明文存储**
- 风险等级：🔴 严重
- 位置：查询逻辑
- 影响：数据库泄露后密码暴露

**修复方案**：
```python
import bcrypt

def hash_password(password: str) -> str:
    """哈希密码"""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode(), salt)

def verify_password(password: str, hashed: str) -> bool:
    """验证密码"""
    return bcrypt.checkpw(password.encode(), hashed)

def login(username: str, password: str) -> bool:
    # ✅ 参数化查询 + 密码哈希
    query = "SELECT password_hash FROM users WHERE name = ?"
    result = db.execute(query, (username,))
    if result:
        return verify_password(password, result['password_hash'])
    return False
```

### 🛡️ 安全最佳实践

1. **永远不要信任用户输入**
2. **使用参数化查询**
3. **密码必须哈希存储**
4. **使用HTTPS传输**
5. **实施速率限制**

### 📊 安全评分

| 维度 | 当前 | 修复后 | 工具 |
|------|------|--------|------|
| SQL注入 | 0/10 | 10/10 | 参数化查询 |
| 密码安全 | 0/10 | 10/10 | bcrypt |
| 输入验证 | 2/10 | 8/10 | 验证逻辑 |
| **总分** | **2/30** | **28/30** | - |

### 🔗 相关规范章节
- [安全编码规范 - SQL注入防护](#安全编码规范)
- [安全编码规范 - 认证授权](#安全编码规范)
```

## 学习模式

### 输入
```
这段代码有什么问题？应该如何改进？

[粘贴代码]
```

### 输出
```
## 代码分析

### 发现的问题
[列出所有问题]

### 改进方案
[提供完整的改进代码]

### 改进说明
[解释每个改进点]

### 相关规范
[引用规范文档相关章节]

### 学习建议
[推荐进一步学习的内容]
```

## Check清单模板

### Python代码检查清单

```markdown
## Python代码规范检查清单

### 基础规范
- [ ] 符合PEP 8
- [ ] 缩进使用4空格
- [ ] 行长度≤88字符
- [ ] 命名符合规范

### 类型注解
- [ ] 所有函数有类型注解
- [ ] 参数类型准确
- [ ] 返回值类型准确

### 文档
- [ ] 所有函数有docstring
- [ ] Docstring包含Args
- [ ] Docstring包含Returns
- [ ] Docstring包含Raises

### 错误处理
- [ ] 异常处理具体
- [ ] 不使用裸except
- [ ] 错误消息清晰

### 现代特性
- [ ] 考虑使用dataclass
- [ ] 考虑使用contextlib
- [ ] 考虑使用类型别名
```

### JavaScript/TypeScript检查清单

```markdown
## TypeScript代码规范检查清单

### 基础规范
- [ ] 符合ESLint规则
- [ ] 使用Prettier格式化
- [ ] 命名符合规范

### 类型系统
- [ ] 使用类型注解
- [ ] 避免any类型
- [ ] 使用接口定义对象

### 异步处理
- [ ] 使用async/await
- [ ] 错误处理完善
- [ ] 避免回调地狱

### React（如适用）
- [ ] 组件结构清晰
- [ ] State使用合理
- [ ] Effects依赖正确
```

### C语言检查清单

```markdown
## C代码规范检查清单

### 命名规范
- [ ] 函数命名：subsystem_verb_object
- [ ] 宏定义：UPPER_CASE
- [ ] 结构体：lowercase_with_underscores
- [ ] 常量：UPPER_CASE

### 内存管理
- [ ] 检查malloc返回值
- [ ] 成对使用malloc/free
- [ ] 释放后置NULL
- [ ] 避免内存泄漏

### const正确性
- [ ] 使用const保护不应修改的数据
- [ ] 指针const使用正确
- [ ] 函数参数适当使用const

### 错误处理
- [ ] 检查所有返回值
- [ ] 使用errno获取错误详情
- [ ] 错误消息清晰有用
- [ ] 资源在错误路径正确释放

### 安全性
- [ ] 避免缓冲区溢出
- [ ] 检查数组边界
- [ ] 使用安全的字符串函数（strncpy, snprintf）
- [ ] 验证输入参数

### 代码风格
- [ ] 缩进一致（建议4空格）
- [ ] 大括号风格一致
- [ ] 每行一个声明
- [ ] 有意义的注释
```

### Go语言检查清单

```markdown
## Go代码规范检查清单

### 命名规范
- [ ] 包名：小写单词，无下划线
- [ ] 导出名称：大写字母开头（PascalCase）
- [ ] 私有名称：小写字母开头（camelCase）
- [ ] 接口名：-er后缀（Reader, Writer）

### 错误处理
- [ ] 检查所有error返回值
- [ ] 避免忽略error（用_明确忽略）
- [ ] 使用errors.Wrap添加上下文
- [ ] 错误消息清晰有用

### 并发安全
- [ ] goroutine正确同步
- [ ] channel使用正确
- [ ] 避免数据竞争
- [ ] 使用context进行取消

### 代码风格
- [ ] 使用gofmt格式化
- [ ] 使用go vet检查
- [ ] 遵循Effective Go
- [ ] 避免常见Go陷阱

### 结构设计
- [ ] 接口设计合理（小而专注）
- [ ] 避免不必要的导出
- [ ] 使用组合而非继承
- [ ] defer用于资源清理
```

### Java语言检查清单

```markdown
## Java代码规范检查清单

### 命名规范
- [ ] 类名：PascalCase
- [ ] 方法名：camelCase
- [ ] 常量：UPPER_SNAKE_CASE
- [ ] 包名：全小写点分隔

### 代码结构
- [ ] 遵循标准目录结构
- [ ] 类职责单一
- [ ] 正确使用访问修饰符
- [ ] 避免循环依赖

### 异常处理
- [ ] 使用具体异常类型
- [ ] 避免捕获通用Exception
- [ ] 使用try-with-resources
- [ ] 异常消息清晰

### 并发安全
- [ ] 正确使用synchronized
- [ ] 使用并发集合
- [ ] 避免死锁
- [ ] 正确使用线程池

### 最佳实践
- [ ] 使用Optional替代null
- [ ] 使用Stream API
- [ ] 正确使用枚举
- [ ] 正确使用泛型
```

### Shell脚本检查清单

```markdown
## Shell脚本规范检查清单

### 代码规范
- [ ] 使用set -euo pipefail
- [ ] 正确引用变量（"${var}"）
- [ ] 使用[[ ]]而非[ ]
- [ ] 使用函数避免重复

### 错误处理
- [ ] 检查命令返回值
- [ ] 有trap错误处理
- [ ] 提供有用的错误消息
- [ ] 正确清理临时文件

### 可移植性
- [ ] 避免bash特性（如需POSIX）
- [ ] 正确处理路径
- [ ] 检查命令是否存在
- [ ] 避免硬编码路径

### 安全性
- [ ] 避免eval
- [ ] 正确引用变量
- [ ] 避免setuid脚本
- [ ] 清理敏感数据
```

### YAML配置检查清单

```markdown
## YAML配置规范检查清单

### 语法规范
- [ ] 缩进一致（空格非Tab）
- [ ] 正确使用引号
- [ ] 避免多行字符串陷阱
- [ ] 正确使用锚点和别名

### 结构规范
- [ ] 键名使用kebab-case
- [ ] 避免深层嵌套（>3层）
- [ ] 添加必要注释
- [ ] 合理分组配置

### 最佳实践
- [ ] 提供示例配置
- [ ] 使用环境变量
- [ ] 验证配置有效性
- [ ] 文档化所有配置项

### 安全性
- [ ] 避免明文密码
- [ ] 限制文件权限（600）
- [ ] 避免敏感信息
- [ ] 使用配置加密
```

## 快速参考

### 常见问题速查

| 问题 | 检查项 | 规范章节 |
|------|--------|----------|
| 代码难以理解 | 命名、注释、结构 | 通用原则 |
| 性能差 | 算法复杂度、查询优化 | 性能优化规范 |
| 安全漏洞 | 输入验证、SQL注入 | 安全编码规范 |
| 难以维护 | DRY、单一职责 | 通用原则 |
| 类型错误 | 类型注解 | 各语言规范 |

### 工具推荐

```bash
# Python
black .        # 格式化
flake8 .       # lint
mypy .         # 类型检查

# JavaScript/TypeScript
npm run lint   # lint
npm run format # 格式化
npm run type-check # 类型检查

# C
gcc -Wall -Wextra # 启用所有警告
clang-format -i # 格式化
```

## 自动修复建议

### Python自动修复
```bash
# 使用black自动格式化
black .

# 使用isort自动排序导入
isort .

# 使用autoflake自动删除未使用的导入
autoflake --in-place --remove-all-unused-imports file.py
```

### TypeScript自动修复
```bash
# ESLint自动修复
npm run lint -- --fix

# Prettier自动格式化
npm run format

# 类型检查修复（部分情况）
npm run type-check --fix
```

## 代码模板

### Python函数模板
```python
from typing import List, Dict, Optional

def function_name(
    param1: str,
    param2: int,
    optional_param: Optional[Dict[str, str]] = None,
) -> Dict[str, int]:
    """[函数功能描述]

    Args:
        param1: [参数1描述]
        param2: [参数2描述]
        optional_param: [可选参数描述]

    Returns:
        [返回值描述]

    Raises:
        ValueError: [何时抛出此异常]
        ConnectionError: [何时抛出此异常]

    Examples:
        >>> function_name("test", 123)
        {'result': 'value'}
    """
    if optional_param is None:
        optional_param = {}

    # 实现逻辑
    return {"result": param2}
```

### TypeScript函数模板
```typescript
interface FunctionResult {
    // 定义返回类型
}

async function functionName(
    param1: string,
    param2: number
): Promise<FunctionResult> {
    /**
     * [函数功能描述]
     * @param param1 - [参数1描述]
     * @param param2 - [参数2描述]
     * @returns [返回值描述]
     * @throws {Error} [何时抛出此异常]
     */
    try {
        // 实现逻辑
        return {} as FunctionResult;
    } catch (error) {
        console.error('Function failed:', error);
        throw error;
    }
}
```

### C函数模板
```c
/**
 * @brief [函数功能描述]
 * @param param1 [参数1描述]
 * @param param2 [参数2描述]
 * @return [返回值描述]
 */
int function_name(const char *param1, int param2)
{
    // 参数检查
    if (!param1) {
        errno = EINVAL;
        return -1;
    }

    // 实现逻辑
    return 0;
}
```

## 学习路径

### Python进阶路径
```
1. 基础语法 → PEP 8规范
2. 类型系统 → typing模块
3. 现代特性 → dataclass、contextlib
4. 异步编程 → asyncio
5. 性能优化 → 性能分析工具
```

### TypeScript进阶路径
```
1. 基础类型 → 接口和类型别名
2. 高级类型 → Utility Types
3. 泛型编程 → 泛型约束
4. 类型收窄 → 类型守卫
5. React + TS → 组件类型最佳实践
```

### C语言进阶路径
```
1. 基础语法 → 命名约定
2. 内存管理 → malloc/free最佳实践
3. const正确性 → const使用
4. 指针进阶 → 函数指针
5. 性能优化 → 优化技巧
```

## 常见错误模式

### Python错误模式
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

### TypeScript错误模式
```typescript
// ❌ 错误1：使用any
function process(data: any): any {
    return data.map((item: any) => item.value);
}

// ✅ 正确1：明确类型
interface DataItem {
    value: string;
}

function process(data: DataItem[]): string[] {
    return data.map(item => item.value);
}

// ❌ 错误2：类型断言滥用
const user = data as User;  // 强制转换，可能不安全

// ✅ 正确2：类型守卫
function isUser(data: any): data is User {
    return 'id' in data && 'name' in data;
}

if (isUser(data)) {
    const user = data;  // TypeScript知道这是User类型
}
```

### C语言错误模式
```c
// ❌ 错误1：字符串比较错误
char *str1 = "hello";
if (str1 == "world") {  // 比较的是指针，不是内容
    // ...
}

// ✅ 正确1：使用strcmp
if (strcmp(str1, "world") == 0) {
    // ...
}

// ❌ 错误2：忘记分配字符串空间
char *str;
strcpy(str, "hello");  // str未分配内存

// ✅ 正确2：使用栈分配或动态分配
char str[100];
strcpy(str, "hello");

// 或者
char *str = malloc(strlen("hello") + 1);
if (str) {
    strcpy(str, "hello");
    // ...
    free(str);
}

// ❌ 错误3：返回局部变量指针
char* get_string() {
    char str[] = "hello";
    return str;  // 返回指向栈内存的指针
}

// ✅ 正确3：使用静态分配或动态分配
char* get_string() {
    static char str[] = "hello";
    return str;  // 静态存储区，安全
}
```

## 快速修复清单

### Python快速修复
```markdown
## 快速修复清单

### 1. 添加类型注解
- [ ] 函数参数
- [ ] 函数返回值
- [ ] 变量声明（复杂类型）

### 2. 添加文档字符串
- [ ] 函数功能描述
- [ ] Args部分
- [ ] Returns部分
- [ ] Raises部分（如有异常）

### 3. 改进命名
- [ ] 变量名有意义
- [ ] 函数名使用动词
- [ ] 常量名使用大写

### 4. 异常处理
- [ ] 具体异常类型
- [ ] 不使用裸except
- [ ] 适当记录日志

### 5. 代码风格
- [ ] 运行black格式化
- [ ] 运行flake8检查
- [ ] 运行mypy类型检查
```

### TypeScript快速修复
```markdown
## 快速修复清单

### 1. 类型定义
- [ ] 使用interface定义对象
- [ ] 使用type定义联合类型
- [ ] 避免使用any

### 2. 异步处理
- [ ] 使用async/await
- [ ] 错误处理完善
- [ ] 避免回调地狱

### 3. 代码风格
- [ ] 运行ESLint
- [ ] 运行Prettier
- [ ] 修复类型错误
```

## 实用技巧

### 代码审查技巧
1. **先看大框架**：理解代码结构和意图
2. **再看细节**：检查具体实现
3. **关注边界**：检查空值、异常、边界条件
4. **考虑性能**：评估算法和查询效率
5. **检查安全**：查找潜在漏洞

### 自我审查技巧
1. **代码审查前**：自己先审查一遍
2. **运行工具**：自动格式化、lint、类型检查
3. **写测试**：确保测试覆盖充分
4. **读文档**：确保符合项目规范
5. **寻求反馈**：主动请求同事审查
