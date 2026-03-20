# Bug Fix Workflow Guide

指导开发者完成Bug修复的完整流程，从问题发现到部署验证，确保系统化地解决问题。

## 适用场景

- 发现Bug需要修复
- 生产环境紧急问题处理
- 需要系统化地排查和修复问题
- 需要跟踪Bug修复进度

## 使用方式

### 方式1：开始Bug修复流程

```
我发现一个Bug：[描述Bug现象]

环境信息：
- 版本：[版本号]
- 错误日志：[粘贴错误日志]
- 复现步骤：[描述如何复现]
```

### 方式2：特定阶段指导

```
我在Bug修复的[阶段名]阶段，遇到了问题：
[描述具体问题]

当前情况：
[提供上下文信息]
```

### 方式3：根因分析

```
请帮我分析这个Bug的根本原因：

问题现象：[描述]
错误信息：[粘贴]
相关代码：[粘贴代码]
```

## Bug修复流程

本技能会引导你完成以下5个阶段：

### Phase 1: 问题发现与复现 🔍

**目标**：收集完整信息，能够稳定复现问题

**输出**：
- 问题分类（P0/P1/P2）
- 复现脚本
- 影响范围评估

**关键检查**：
- [ ] 收集错误日志/堆栈信息
- [ ] 记录环境信息（版本、配置）
- [ ] 明确实际行为 vs 预期行为
- [ ] 创建最小复现路径
- [ ] 评估紧急程度

### Phase 2: 根因诊断 🧐

**目标**：找到问题的根本原因

**输出**：
- 5 Whys分析结果
- 根因描述
- 问题定位（具体代码位置）

**关键检查**：
- [ ] 定位到具体代码位置
- [ ] 使用5 Whys分析根因
- [ ] 确认不是表面症状
- [ ] 理解问题触发条件

**工具推荐**：
- Python: pdb, ipdb, logging
- C: gdb, valgrind, AddressSanitizer
- JavaScript/Node.js: Chrome DevTools, ndb
- Go: pprof, delve, race detector
- Java: JDB, VisualVM, YourKit
- Shell: bash -x, set -x, shellcheck

### Phase 3: 方案设计 📋

**目标**：设计最小化、安全的修复方案

**输出**：
- 修复方案文档
- 影响范围分析
- 测试计划
- 回滚方案

**关键检查**：
- [ ] 遵循最小修改原则
- [ ] 评估影响范围
- [ ] 识别潜在风险
- [ ] 设计回归测试
- [ ] 准备回滚方案

**方案模板**：
```markdown
## Bug修复方案

**问题描述**：
- Bug: [简要描述]
- 根因: [5 Whys分析结果]

**修复方案**：
1. [具体修改点1]
2. [具体修改点2]

**影响范围**：
- 修改文件: [文件列表]
- 影响模块: [模块列表]

**风险点**：
- [风险1] - [缓解措施]

**测试计划**：
- [ ] 单元测试
- [ ] 集成测试
- [ ] 回归测试
```

### Phase 4: 修复实现 🔧

**目标**：实现修复并验证

**输出**：
- 修复后的代码
- 新增的测试用例
- 本地验证结果

**关键检查**：
- [ ] 创建bugfix分支
- [ ] 先写测试（TDD）
- [ ] 实现修复
- [ ] 运行完整测试套件
- [ ] 测试覆盖率不降低
- [ ] 代码符合规范

**开发流程**：
```bash
# 1. 创建分支
git checkout -b bugfix/issue-description-1234

# 2. 实现修复（TDD方式）
# 先写测试，确保测试失败
pytest tests/test_fix.py -v  # 应该失败

# 3. 实现修复代码
# [编写修复代码...]

# 4. 运行完整测试套件
pytest tests/ -v --cov=. --cov-fail-under=80

# 5. 代码质量检查
black . --check
flake8 .
mypy .

# 6. 手动验证修复
# - 复现原问题，确认已修复
# - 测试边界条件
# - 运行相关功能测试

# ⚠️ 重要：不要立即提交！
# 确保所有测试通过后再考虑提交
```

**测试验证流程**：
```markdown
## 修复后验证流程

### 1. 自动化测试
```bash
# 运行单元测试
pytest tests/ -v

# 运行集成测试
pytest tests/integration/ -v

# Check测试覆盖率
pytest --cov=. --cov-report=term-missing
```

### 2. 手动验证
- [ ] 原问题已修复
- [ ] 边界条件测试通过
- [ ] 相关功能未受影响
- [ ] 性能无明显退化

### 3. 代码审查
```bash
# 查看修改内容
git diff

# 查看暂存的修改
git diff --staged
```

### 4. 提交前确认
```bash
# 确认修改文件
git status

# 确认所有测试通过
pytest tests/ -v

# ✅ After all tests pass, ask user
"All tests passed, fix code is ready.
 Do you want me to create a commit, or would you like to review it yourself first?"
```

### Phase 5: 验证与部署 ✅

**目标**：确保修复有效且无副作用

**输出**：
- 验证报告
- 部署检查清单
- 监控指标

**关键检查**：
- [ ] 问题症状已消失
- [ ] 边界条件测试通过
- [ ] 回归测试通过
- [ ] 性能无退化
- [ ] 文档已更新
- [ ] 代码审查批准

**验证清单**：
```markdown
## Bug修复验证清单

**功能验证**：
- [ ] 问题症状已消失
- [ ] 预期行为正常
- [ ] 边界条件测试通过
- [ ] 回归测试通过

**性能验证**（如有影响）：
- [ ] 性能测试通过
- [ ] 无性能退化

**代码质量**：
- [ ] 代码符合规范
- [ ] 无新增警告
- [ ] 测试覆盖充分
- [ ] 代码审查批准

**文档更新**：
- [ ] CHANGELOG已更新
- [ ] 相关文档已同步
```

## 问题分类与响应

| 类型 | 优先级 | 分支 | 响应时间 |
|------|--------|------|----------|
| 崩溃/coredump | 🔴 P0 | hotfix/ | 1小时内 |
| 数据丢失 | 🔴 P0 | hotfix/ | 1小时内 |
| 功能完全不可用 | 🔴 P0 | hotfix/ | 4小时内 |
| 性能严重退化 | 🟡 P1 | bugfix/ | 1天内 |
| 偶发性错误 | 🟡 P1 | bugfix/ | 1周内 |
| UI问题 | 🟢 P2 | bugfix/ | 2周内 |

## 根因分析技术

### 5 Whys分析法

```
问题: [现象]

Why 1: 为什么？
  → [原因1]

Why 2: 为什么？
  → [原因2]

Why 3: 为什么？
  → [原因3]

Why 4: 为什么？
  → [原因4]

Why 5: 为什么？
  → [根本原因]
```

### 常见陷阱避免

| 陷阱 | 问题 | 解决方案 |
|------|------|----------|
| 只修复症状 | 根因未解决 | 使用5 Whys分析 |
| 引入新bug | 回归不足 | 运行完整测试套件 |
| 忽略边界 | 边界条件失败 | 测试边界值、null、空 |
| 日志不足 | 难以调试 | 添加关键路径日志 |
| 性能退化 | 修复变慢 | 运行性能测试 |

## 调试工具指南

### Python
```bash
# pdb断点调试
python -m pdb app.py
import pdb; pdb.set_trace()

# ipdb增强版
pip install ipdb
export PYTHONBREAKPOINT=ipdb.set_trace

# pytest调试
pytest tests/test_app.py -v -s --pdb
```

### C语言
```bash
# gdb调试
gdb --args ./myapp --verbose
(gdb) run
(gdb) bt
(gdb) print variable

# valgrind检测内存
valgrind --leak-check=full ./myapp

# AddressSanitizer
gcc -fsanitize=address -g myapp.c
./a.out
```

### Node.js
```bash
# Chrome DevTools
node --inspect-brk app.js

# ndb改进版
npm install -g ndb
ndb app.js
```

## 示例对话

### 开始Bug修复

**用户**：
```
我发现一个Bug：用户登录后报错500

环境信息：
- 版本：v1.2.0
- 错误日志：AttributeError: 'NoneType' object has no attribute 'id'
- 复现步骤：新用户注册后立即登录
```

**助手**：
```
## Phase 1: 问题发现与复现

**问题分类**：🟡 P1 - 功能受影响但可绕过

**下一步**：
1. 提供完整的错误堆栈信息
2. 确认是否可以稳定复现
3. 检查相关代码

请提供：
- 完整的错误堆栈（stack trace）
- 相关代码片段（用户登录逻辑）
- 数据库查询日志（如有）

我将帮你定位问题并制定修复方案。
```

### 根因分析

**用户**：
```
请分析根因：

错误信息：
Traceback (most recent call last):
  File "app.py", line 123, in login
    user = User.query.get(user_id)
AttributeError: 'NoneType' object has no attribute 'id'

相关代码：
def login(user_id):
    user = User.query.get(user_id)
    return user.id
```

**助手**：
```
## Phase 2: 根因诊断

**5 Whys分析**：

Why 1: 为什么AttributeError?
  → user对象是None

Why 2: 为什么user是None?
  → User.query.get()返回None（用户不存在）

Why 3: 为什么用户不存在?
  → 新用户注册后可能还没写入数据库
  → 或者user_id错误

Why 4: 为什么没有检查？
  → 代码假设用户一定存在

Why 5: 为什么没有假设？
  → 缺少空值检查

**根因**：缺少空值检查，假设用户一定存在

**定位**：app.py line 123

**修复方案**：
```python
def login(user_id):
    user = User.query.get(user_id)
    if not user:
        raise ValueError(f"User {user_id} not found")
    return user.id
```

是否需要我帮你实现修复？
```

## 进度跟踪

使用本技能时，会自动跟踪：
- 当前所在阶段
- 已完成的检查项
- 待处理的任务
- 阻塞问题

## 紧急Bug快速通道

对于P0级紧急Bug，使用**紧急模式**：

```
紧急Bug：[描述]

症状：
- [影响范围]
- [业务影响]

需要：
- 立即回滚？
- 紧急补丁？
- 临时方案？
```

紧急模式会：
- 跳过非必要步骤
- 优先恢复服务
- 提供临时解决方案
- 事后完善修复

## 常见Bug模式识别

### 空指针/None引用
```python
# 症状
AttributeError: 'NoneType' object has no attribute 'xxx'

# 常见原因
- 数据库查询返回None
- 配置项未设置
- 函数返回None未检查

# 修复方案
def get_user(user_id: int) -> User:
    user = db.query.get(user_id)
    if not user:
        raise ValueError(f"User {user_id} not found")
    return user
```

### 竞态条件
```python
# 症状
- 数据不一致
- 间歇性错误
- 数据损坏

# 常见原因
- 多线程/进程并发访问
- 缺少锁保护
- 检查后使用（TOCTOU）

# 修复方案
import threading

lock = threading.Lock()

def update_user(user_id: int, data: dict):
    with lock:
        user = db.query.get(user_id)
        user.update(data)
        db.commit()
```

### 内存泄漏
```c
// 症状
- 内存使用持续增长
- 程序变慢
- OOM killed

// 常见原因
- malloc未free
- 循环引用
- 未释放资源

// 修复方案
void process() {
    char *buffer = malloc(size);
    if (buffer) {
        // 处理
        free(buffer);  // 确保释放
        buffer = NULL;
    }
}
```

### 性能退化
```python
# 症状
- 响应时间变长
- CPU使用率100%
- 数据库慢查询

# 常见原因
- N+1查询
- 缺少索引
- 算法复杂度高
- 缓存失效

# 修复方案
# 使用索引
CREATE INDEX idx_user_id ON orders(user_id);

# 使用缓存
from functools import lru_cache

@lru_cache(maxsize=1000)
def get_user(user_id: int):
    return db.query.get(user_id)
```

## 日志分析技巧

### 快速定位错误
```bash
# Python应用日志
tail -f app.log | grep ERROR
grep "ERROR" app.log | tail -100

# 查找特定时间段
grep "2024-03-19 10:" app.log

# 查找特定用户
grep "user_id=123" app.log

# 统计错误类型
grep "ERROR" app.log | awk -F':' '{print $3}' | sort | uniq -c
```

### 系统资源监控
```bash
# CPU使用
top -p $(pidof myapp)

# 内存使用
ps aux | grep myapp
pmap $(pidof myapp)

# 网络连接
netstat -anp | grep $(pidof myapp)
lsof -p $(pidof myapp) -i

# 文件描述符
lsof -p $(pidof myapp) | wc -l
```

### 数据库性能分析
```sql
-- 慢查询日志
SELECT * FROM pg_stat_statements
ORDER BY mean_exec_time DESC
LIMIT 10;

-- 锁等待
SELECT * FROM pg_stat_activity
WHERE state != 'idle';

-- 表大小
SELECT
    schemaname,
    tablename,
    pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename))
FROM pg_tables
ORDER BY pg_total_relation_size(schemaname||'.'||tablename) DESC;
```

## 环境隔离

### Docker容器调试
```bash
# 进入容器
docker exec -it container_name /bin/bash

# 查看日志
docker logs container_name --tail 100

# 复制文件到容器
docker cp local_file container_name:/path/

# 从容器复制文件
docker cp container_name:/path/file local_file
```

### Python虚拟环境
```bash
# Create隔离环境
python -m venv debug_env
source debug_env/bin/activate

# 安装调试版本
pip install -e .

# 运行调试
python -m pdb app.py
```

### 最小复现环境
```python
# Create独立的复现脚本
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

## 性能问题诊断

### Python性能分析
```bash
# 使用cProfile
python -m cProfile -o profile.stats myapp.py
python -m pstats profile.stats

# 使用memory_profiler
pip install memory_profiler
python -m memory_profiler myapp.py

# 使用line_profiler
pip install line_profiler
kernprof -l -v myapp.py
```

### 数据库性能分析
```sql
-- 分析查询计划
EXPLAIN ANALYZE SELECT * FROM users WHERE id = 123;

-- 查看索引使用情况
SELECT * FROM pg_stat_user_tables;

-- 查看表统计信息
ANALYZE TABLE users;
```

### 网络问题诊断
```bash
# 测试连接
curl -v http://localhost:8080/health

# 查看DNS
nslookup api.example.com

# 追踪路由
traceroute api.example.com

# 测试端口
telnet localhost 8080
nc -zv localhost 8080
```

## 回滚决策指南

### 何时回滚
```
考虑回滚的情况：
✅ 服务完全不可用
✅ 数据损坏或丢失
✅ 严重性能退化（>50%影响）
✅ 安全漏洞被利用
✅ 关键业务流程中断

可以观察的情况：
⏸️ 错误率轻微增加（<1%）
⏸️ 非关键功能异常
⏸️ 性能轻微下降（<10%）
```

### 回滚步骤
```bash
# 1. 快速评估
# Check监控指标
# 确认问题范围

# 2. 执行回滚
git revert <commit-hash>
# 或
git checkout <previous-tag>

# 3. 紧急部署
# 使用自动化部署工具
# 或手动部署

# 4. 验证
# Check服务恢复
# 监控指标正常

# 5. 事后分析
# 写事故报告
# 制定预防措施
