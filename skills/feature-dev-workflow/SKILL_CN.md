# Feature Development Workflow Guide

指导开发者完成需求实现的完整流程，从需求理解到部署监控，确保系统化地交付高质量功能。

## 适用场景

- 开发新功能
- 实现产品需求
- 重构现有模块
- 技术债务偿还
- 需要系统化的开发流程

## 使用方式

### 方式1：开始需求实现

```
我需要实现一个功能：[描述功能需求]

需求详情：
- 功能目标：[要解决什么问题]
- 用户场景：[谁使用、如何使用]
- 验收标准：[如何算完成]
```

### 方式2：特定阶段指导

```
我在需求实现的[阶段名]阶段，需要帮助：

当前情况：
[描述当前状态和遇到的问题]
```

### 方式3：技术设计评审

```
请评审我的技术设计方案：

功能描述：[简要描述]
技术方案：[方案描述]
架构设计：[架构描述]

需要评审：
- 架构合理性
- 技术选型
- 潜在风险
- 改进建议
```

### 方式4：工作量估算

```
请帮我估算这个功能的工作量：

功能需求：[详细需求]
技术栈：[Python/C/JavaScript等]
复杂度：[简单/中等/复杂]
```

## 需求实现流程

本技能会引导你完成以下7个阶段：

### Phase 1: 需求理解 📝

**目标**：明确需求，避免误解和返工

**关键问题**：
- 具体功能是什么？
- 要解决什么问题？
- 成功的标准是什么？
- 边界条件是什么？（不做什么）
- 性能要求？（响应时间、吞吐量）
- 兼容性要求？（向后兼容、浏览器支持）

**输出**：
- 需求澄清文档
- 验收标准
- 边界条件列表

**检查清单**：
- [ ] 与产品/用户确认需求
- [ ] 明确业务价值
- [ ] 定义验收标准
- [ ] 识别边界条件
- [ ] 明确性能要求
- [ ] 评估兼容性

### Phase 2: 技术设计 🏗️

**目标**：设计可落地的技术方案

**设计内容**：
1. **架构设计**
   - 系统架构图
   - 模块划分
   - 接口定义

2. **数据设计**
   - 数据结构
   - 数据库schema
   - API接口

3. **安全设计**
   - 认证授权
   - 数据保护
   - 安全措施

4. **性能设计**
   - 性能目标
   - 优化策略
   - 缓存方案

**输出**：
- 技术设计文档
- 架构图/流程图
- 接口定义

**检查清单**：
- [ ] 完成技术设计文档
- [ ] 绘制架构图
- [ ] 定义接口
- [ ] 评估技术风险
- [ ] 考虑性能优化
- [ ] 考虑安全措施

### Phase 3: 实现计划 📋

**目标**：拆解任务，估算工作量

**WBS任务拆解**：
| 任务 | 预估 | 依赖 | 风险 | 缓解措施 |
|------|------|------|------|----------|
| 数据模型 | 0.5天 | 无 | 低 | 参考类似功能 |
| 接口实现 | 1天 | 数据模型 | 中 | 技术预研 |
| 核心逻辑 | 2天 | 接口 | 中 | 单元测试 |
| 测试 | 1天 | 核心逻辑 | 低 | 测试框架 |
| 文档 | 0.5天 | 核心逻辑 | 低 | 文档模板 |
| **总计** | **5天** | - | - | **加buffer = 6天** |

**输出**：
- 任务拆解清单
- 时间估算
- 里程碑定义

**检查清单**：
- [ ] 任务拆解完整
- [ ] 工作量估算合理
- [ ] 考虑依赖关系
- [ ] 识别风险点
- [ ] 预留buffer时间

### Phase 4: 编码实现 💻

**目标**：高质量实现功能

**开发流程**：
```bash
# 1. 创建feature分支
git checkout -b feature/new-feature-1234

# 2. 增量开发（TDD方式）
# 先写测试
# 编写测试用例，确保测试失败

# 实现功能
# 编写功能代码

# 运行测试
pytest tests/ -v

# 3. 代码质量检查
black .
flake8 .
mypy .

# ⚠️ 重要：每次commit前都要测试
# 不要累积太多未测试的代码

# 4. 增量提交（测试通过后）
# git commit -m "feat(module): add basic structure (WIP)"
# git commit -m "feat(module): implement core logic"
# git commit -m "test(module): add unit tests"
```

**测试验证流程**：
```markdown
## 代码修改后验证流程

### 1. 自动化测试
```bash
# 单元测试
pytest tests/ -v

# 集成测试
pytest tests/integration/ -v

# 测试覆盖率
pytest --cov=. --cov-report=term-missing --cov-fail-under=80
```

### 2. 代码质量检查
```bash
# 代码格式化
black .

# Lint检查
flake8 . --max-line-length=100

# 类型检查
mypy .
```

### 3. 手动功能验证
- [ ] 核心功能正常工作
- [ ] 边界条件测试通过
- [ ] 错误处理正确
- [ ] 性能满足要求

### 4. 提交前确认
```bash
# 查看修改内容
git diff

# 确认测试通过
pytest tests/ -v

# ✅ After all tests pass, ask user
"Feature implemented, all tests passed.
 View changes: git diff
 Do you want to commit, or would you like to continue refining?"
```

**输出**：
- 实现的功能代码
- 单元测试
- 技术文档

**检查清单**：
- [ ] 遵循代码规范
- [ ] 编写单元测试
- [ ] 本地测试通过
- [ ] 代码自审完成
- [ ] 更新技术文档

### Phase 5: 测试验证 ✅

**目标**：确保功能正确和质量

**测试金字塔**：
```
     /\
    /  \     E2E测试 (3-5个关键场景)
   /____\
  /      \   集成测试 (15-20个API测试)
 /________\
/          \ 单元测试 (80%+ 覆盖率)
```

**测试要求**：
- 单元测试覆盖率 ≥ 80%
- 关键路径有集成测试
- 主要场景有E2E测试
- 性能测试（如涉及性能）
- 安全测试（如涉及安全）

**输出**：
- 测试报告
- 覆盖率报告
- 性能测试结果

**检查清单**：
- [ ] 单元测试通过
- [ ] 集成测试通过
- [ ] E2E测试通过
- [ ] 测试覆盖率达标
- [ ] 性能测试通过（如需要）
- [ ] 手工测试通过

### Phase 6: 审查合并 👀

**目标**：通过代码审查，合并代码

**PR准备**：
```markdown
### Pull Request

#### 变更摘要
[简要描述实现的功能]

### 变更类型
- [x] 新功能

### 测试
- [x] 单元测试已添加
- [x] 集成测试已添加
- [x] 手动测试通过
- [x] 性能测试通过（如需要）

### 文档
- [x] API文档已更新
- [x] README已更新
- [x] CHANGELOG已更新

### 审查要点
1. 架构设计是否合理
2. 代码质量是否达标
3. 测试覆盖是否充分
4. 性能是否可接受
5. 安全是否有漏洞
```

**输出**：
- PR描述文档
- 代码审查意见
- 修改后的代码

**检查清单**：
- [ ] PR描述完整
- [ ] 代码审查批准
- [ ] 审查意见已修改
- [ ] CI检查通过
- [ ] 冲突已解决

### Phase 7: 部署监控 🚀

**目标**：安全部署，监控运行

**部署前检查**：
```markdown
### 部署清单

- [ ] 代码已合并到主分支
- [ ] CI/CD检查通过
- [ ] 测试环境验证通过
- [ ] 性能基准测试通过
- [ ] 监控指标配置完成
- [ ] 回滚方案准备
- [ ] 发布说明已准备
```

**监控指标**：
- 错误率：目标 < 0.1%
- 响应时间：P95 < 500ms
- 资源使用：CPU < 70%, 内存 < 80%
- 业务指标：按具体业务定义

**输出**：
- 部署报告
- 监控仪表板
- 运行状态总结

**检查清单**：
- [ ] 部署成功
- [ ] 监控正常
- [ ] 错误率正常
- [ ] 性能正常
- [ ] 用户反馈良好
- [ ] 回滚方案已准备

## 常见陷阱避免

### 需求理解陷阱

| 陷阱 | 问题 | 解决方案 |
|------|------|----------|
| 需求不明确 | 返工重做 | 充分沟通，确认验收标准 |
| 范围蔓延 | 进度延期 | 明确边界，控制范围 |
| 忽略边界条件 | 质量问题 | 明确不做什么 |

### 技术设计陷阱

| 陷阱 | 问题 | 解决方案 |
|------|------|----------|
| 过度设计 | 复杂度高 | YAGNI原则 |
| 忽视扩展性 | 难以维护 | 预留扩展点 |
| 忽略性能 | 性能差 | 性能测试+监控 |

### 开发实现陷阱

| 陷阱 | 问题 | 解决方案 |
|------|------|----------|
| 低估复杂度 | 进度延期 | 充分调研+30%buffer |
| 忽视测试 | 质量差 | TDD或同步测试 |
| 缺少文档 | 难以维护 | 同步编写文档 |
| 技术债务累积 | 维护困难 | 定期偿还债务 |

## 工作量估算指南

### 复杂度评估

**简单功能**（1-3天）：
- CRUD操作
- 简单表单
- 基础查询

**中等功能**（3-7天）：
- 多表关联
- 业务逻辑复杂
- 需要缓存

**复杂功能**（7-14天）：
- 涉及多个系统
- 性能要求高
- 需要重构

### 估算公式

```
总工作量 = 基础开发时间 × 复杂度系数 × buffer

复杂度系数：
- 简单：1.0
- 中等：1.3
- 复杂：1.5

buffer：
- 新功能：+30%
- 熟悉领域：+20%
- 不熟悉领域：+50%
```

## 示例对话

### 开始需求实现

**用户**：
```
我需要实现用户认证功能

需求详情：
- 功能目标：让用户可以用邮箱和密码登录
- 用户场景：用户在登录页面输入邮箱和密码
- 验收标准：登录成功后跳转到首页
- 性能要求：登录响应时间 < 500ms
```

**助手**：
```
## Phase 1: 需求理解

**需求澄清**：

我需要确认以下几点：

1. **功能范围**：
   - 是否需要注册功能？
   - 是否需要密码重置？
   - 是否需要记住登录状态？

2. **安全要求**：
   - 密码复杂度要求？
   - 是否需要验证码？
   - 是否需要双因素认证？

3. **技术要求**：
   - 使用什么技术栈？
   - 是否有现有用户系统？
   - 数据库结构如何？

4. **边界条件**：
   - 重复注册如何处理？
   - 错误密码多少次后锁定？
   - 登录态保持多久？

请回答这些问题，我将帮你完成技术设计和实现计划。
```

### 技术设计评审

**用户**：
```
请评审我的技术设计方案：

功能描述：用户认证登录
技术方案：使用JWT进行认证
架构设计：
- 前端：React + TypeScript
- 后端：Python + FastAPI
- 数据库：PostgreSQL
```

**助手**：
```
## 示例：技术设计评审

### ✅ 优点

1. **技术栈合理**
   - FastAPI性能好，适合API开发
   - JWT是无状态方案，适合分布式
   - PostgreSQL可靠，支持事务

2. **架构清晰**
   - 前后端分离
   - RESTful API

### ⚠️ 改进建议

**🔴 安全问题**

1. **JWT安全性**
   - 问题：JWT密钥如何存储？
   - 建议：使用环境变量，定期轮换
   - 代码：
     ```python
     import os
     SECRET_KEY = os.getenv("JWT_SECRET_KEY")
     if not SECRET_KEY:
         raise ValueError("JWT_SECRET_KEY not set")
     ```

2. **密码存储**
   - 问题：密码如何存储？
   - 建议：使用bcrypt哈希
   - 代码：
     ```python
     import bcrypt

     def hash_password(password: str) -> str:
         salt = bcrypt.gensalt()
         return bcrypt.hashpw(password.encode(), salt)
     ```

**🟡 性能优化**

3. **登录态管理**
   - 建议：使用Redis缓存JWT黑名单
   - 原因：支持强制登出

4. **数据库优化**
   - 建议：用户表建立索引
   - 代码：
     ```sql
     CREATE INDEX idx_users_email ON users(email);
     ```

### 📋 缺失部分

1. **错误处理**
   - 登录失败如何处理？
   - 服务器错误如何响应？

2. **日志记录**
   - 登录成功/失败日志
   - 异常登录监控

3. **限流**
   - 防暴力破解
   - 建议：使用Redis限流

### 🎯 下一步

1. 完善安全设计
2. 添加错误处理
3. 设计日志和监控
4. 完善后再进入实现阶段

需要我帮你完善技术设计吗？
```

## 技术设计评审框架

### 评审维度清单

**架构合理性**
- [ ] 模块划分清晰，职责单一
- [ ] 接口定义明确，依赖关系合理
- [ ] 扩展性考虑充分，预留扩展点
- [ ] 技术选型有明确依据

**安全性**
- [ ] 认证授权机制完善
- [ ] 敏感数据保护措施
- [ ] 输入验证和输出编码
- [ ] 防常见攻击（SQL注入、XSS等）

**性能**
- [ ] 性能目标明确且可测量
- [ ] 瓶颈识别和优化方案
- [ ] 缓存策略合理
- [ ] 数据库查询优化

**可维护性**
- [ ] 代码结构清晰
- [ ] 命名规范统一
- [ ] 错误处理完善
- [ ] 日志记录充分

**可测试性**
- [ ] 模块易于单元测试
- [ ] 依赖可mock
- [ ] 测试数据准备方案
- [ ] 集成测试策略

### 技术决策记录模板

```markdown
## [决策标题] - [日期]

### 上下文
[描述需要决策的背景和问题]

### 考虑的方案
| 方案 | 优点 | 缺点 |
|------|------|------|
| 方案A | ... | ... |
| 方案B | ... | ... |

### 决策
选择：[方案A]

### 理由
1. [理由1]
2. [理由2]

### 影响
- 正面影响：[描述]
- 负面影响：[描述]
- 风险：[描述及缓解措施]

### 何时重新考虑
[描述在什么情况下需要重新评估这个决策]
```

## 增量开发策略

### 迭代规划

**第一轮：基础框架** (20% 时间)
```python
# 目标：搭建基础结构，验证技术可行性
# 产出：可运行的最小骨架
class FeatureSkeleton:
    def __init__(self):
        self.config = {}
        self.logger = setup_logger()

    def main_method(self):
        # TODO: 实现核心逻辑
        pass
```

**第二轮：核心功能** (50% 时间)
```python
# 目标：实现主要业务逻辑
# 产出：功能完整，无测试
class FeatureSkeleton:
    def main_method(self):
        # 核心业务逻辑实现
        result = self.process_data()
        return self.transform(result)
```

**第三轮：测试完善** (20% 时间)
```python
# 目标：添加完整测试覆盖
# 产出：测试覆盖率 ≥ 80%
def test_main_method():
    feature = FeatureSkeleton()
    assert feature.main_method() == expected
```

**第四轮：优化文档** (10% 时间)
```python
# 目标：性能优化和文档完善
# 产出：文档齐全，性能达标
```

### 原型验证方法

**技术原型** (1-2天)
```python
# Validate技术可行性
def prototype_api_integration():
    """验证第三方API是否可用"""
    try:
        client = APIClient()
        response = client.test_call()
        return response.status == 200
    except Exception as e:
        log.error(f"原型验证失败: {e}")
        return False
```

**UI原型** (1天)
```python
# Validate用户体验
# 使用前端框架快速搭建可交互原型
# 收集用户反馈后再实现后端
```

## 测试策略详解

### 单元测试模式

**测试命名规范**
```python
def test_[method]_[scenario]_[expected]()
    # 方法_场景_预期结果

def test_user_login_with_valid_credentials_return_success():
    user = User(email="test@example.com", password="validpass")
    result = user.login()
    assert result.success == True
```

**测试数据构建**
```python
# ❌ 不好：硬编码测试数据
def test_process():
    data = {"name": "test", "value": 123}
    assert process(data) == "expected"

# ✅ 好：使用工厂模式
@pytest.fixture
def sample_data():
    return DataFactory.create(name="test", value=123)

def test_process(sample_data):
    assert process(sample_data) == "expected"
```

**边界测试模板**
```python
class TestFeature:
    def test_normal_case(self):
        """正常场景"""
        assert function(normal_input) == expected

    def test_boundary_min(self):
        """最小边界"""
        assert function(min_value) == expected

    def test_boundary_max(self):
        """最大边界"""
        assert function(max_value) == expected

    def test_empty_input(self):
        """空输入"""
        assert function(empty) == expected

    def test_invalid_input(self):
        """无效输入"""
        with pytest.raises(ValueError):
            function(invalid)
```

### 集成测试策略

**API测试模板**
```python
def test_api_create_order():
    response = client.post("/api/orders", json={
        "user_id": 1,
        "items": [{"product_id": 1, "quantity": 2}]
    })

    assert response.status_code == 201
    assert response.json()["order_id"] > 0
    assert response.json()["total"] == 200

    # Validate数据库状态
    order = db.query(Order).get(response.json()["order_id"])
    assert order is not None
    assert order.status == "pending"
```

### E2E测试场景

**关键用户旅程**
```python
def test_user_purchase_flow():
    # 1. 用户注册
    page.goto("/register")
    page.fill("email", "test@example.com")
    page.fill("password", "securepass")
    page.click("button[type=submit]")

    # 2. 浏览商品
    page.goto("/products")
    page.click("text=Product 1")

    # 3. 添加到购物车
    page.click("text=Add to Cart")

    # 4. 结账
    page.goto("/cart")
    page.click("text=Checkout")
    page.fill("card_number", "4111111111111111")
    page.click("text=Pay")

    # 5. 验证订单确认
    assert page.url == "/order/confirmation"
    assert page.text("content") includes "Order #"
```

## 部署最佳实践

### 部署前验证清单

**自动化检查**
```bash
#!/bin/bash
# pre-deploy-check.sh

echo "🔍 运行部署前检查..."

# 1. 代码质量检查
echo "▶️ 运行linter..."
black . --check
flake8 . --max-line-length=100
mypy .

# 2. 运行测试
echo "▶️ 运行测试套件..."
pytest --cov=. --cov-fail-under=80

# 3. 安全扫描
echo "▶️ 安全扫描..."
bandit -r . --skip B101
safety check

# 4. 依赖检查
echo "▶️ 检查依赖..."
pip-audit

# 5. 版本一致性
echo "▶️ 检查版本..."
python -c "import myapp; print(myapp.__version__)"

echo "✅ 所有检查通过"
```

### 回滚策略

**数据库迁移回滚**
```python
# migrations/versions/001_add_feature.py
def upgrade():
    op.create_table('new_feature',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('data', sa.String(), nullable=False)
    )

def downgrade():
    # 回滚时如何处理已有数据？
    # 选项1：保留数据，重命名表
    op.rename_table('new_feature', 'new_feature_deprecated')

    # 选项2：备份数据后删除
    op.execute("CREATE TABLE new_feature_backup AS SELECT * FROM new_feature")
    op.drop_table('new_feature')
```

**功能开关回滚**
```python
# features.py
from functools import lru_cache
import os

@lru_cache()
def is_feature_enabled(feature_name: str) -> bool:
    """通过环境变量控制功能开关"""
    return os.getenv(f"ENABLE_{feature_name.upper()}", "false") == "true"

# usage.py
if is_feature_enabled("new_checkout"):
    render_new_checkout()
else:
    render_legacy_checkout()
```

### 灰度发布策略

**按用户ID灰度**
```python
def should_use_new_feature(user_id: int) -> bool:
    """基于用户ID的灰度策略"""
    # 10%的用户使用新功能
    return user_id % 10 == 0

# 渐进式扩大
# Week 1: user_id % 10 == 0 (10%)
# Week 2: user_id % 5 == 0 (20%)
# Week 3: user_id % 2 == 0 (50%)
# Week 4: 全部用户 (100%)
```

**按地域灰度**
```python
def should_use_new_feature_region(region: str) -> bool:
    """基于地域的灰度策略"""
    allowed_regions = {"cn-north-1", "us-west-1"}
    return region in allowed_regions
```

## 进度跟踪模板

### 每日进度报告

```markdown
## Feature开发进度 - [日期]

### 今日完成
- [x] 数据库schema设计
- [x] API接口定义
- [x] 基础框架搭建

### 进行中
- [ ] 核心业务逻辑实现 (60%)
  - 已完成：用户认证
  - 进行中：订单处理
  - 待开始：支付集成

### 计划明日
- 完成订单处理逻辑
- 开始支付集成
- 编写单元测试

### 阻塞问题
无

### 风险提醒
- 第三方支付API文档不完整，可能需要额外调研时间

### Update时间估算
- 原估算：5天
- 当前估算：6天 (+1天，因支付API复杂度)
```

### 里程碑跟踪

```markdown
## 里程碑进度

| 里程碑 | 计划日期 | 实际日期 | 状态 | 备注 |
|--------|----------|----------|------|------|
| M1: 设计完成 | Day 2 | Day 2 | ✅ | 按时完成 |
| M2: 开发完成 | Day 5 | Day 6 | ⚠️ | 延期1天 |
| M3: 测试完成 | Day 6 | Day 7 | ⏳ | 预计延期1天 |
| M4: 上线发布 | Day 7 | Day 8 | ⏳ | 跟进调整 |

### 关键路径
```
设计 → 开发 → 测试 → 发布
  ✅    ⚠️     ⏳     ⏳
```

### 资源消耗
- 开发时间：6/5 天 (120%)
- 测试时间：1/1 天 (预计)
- 缓冲时间：已用1天，剩余0天
```

## 常见实现模式

### Python异步处理模式

```python
# ❌ 不好：同步阻塞
def fetch_multiple_users(user_ids: list[int]) -> list[User]:
    users = []
    for user_id in user_ids:
        user = db.query(User).get(user_id)  # 阻塞
        users.append(user)
    return users

# ✅ 好：异步并发
import asyncio

async def fetch_multiple_users(user_ids: list[int]) -> list[User]:
    async def fetch_user(user_id: int):
        return await db.async_get(User, user_id)

    tasks = [fetch_user(uid) for uid in user_ids]
    return await asyncio.gather(*tasks)
```

### 事务处理模式

```python
# ❌ 不好：缺少事务保护
def transfer_money(from_id: int, to_id: int, amount: float):
    from_account = db.query(Account).get(from_id)
    from_account.balance -= amount
    db.commit()  # 第一个提交

    to_account = db.query(Account).get(to_id)
    to_account.balance += amount
    db.commit()  # 如果这里失败，前面已提交

# ✅ 好：使用事务
def transfer_money(from_id: int, to_id: int, amount: float):
    try:
        with db.transaction():  # 自动回滚
            from_account = db.query(Account).get(from_id)
            to_account = db.query(Account).get(to_id)

            from_account.balance -= amount
            to_account.balance += amount

            if from_account.balance < 0:
                raise ValueError("余额不足")

            db.commit()
    except Exception as e:
        db.rollback()
        raise
```

### 缓存策略模式

```python
from functools import lru_cache
import hashlib
import json

class DataService:
    # ❌ 不好：每次都查询数据库
    def get_user(self, user_id: int):
        return db.query(User).get(user_id)

    # ✅ 好：使用内存缓存
    @lru_cache(maxsize=1000)
    def get_user_cached(self, user_id: int):
        return db.query(User).get(user_id)

    # ✅ 更好：Redis缓存 + 失效策略
    def get_user_with_cache(self, user_id: int):
        cache_key = f"user:{user_id}"

        # 尝试从缓存获取
        cached = redis.get(cache_key)
        if cached:
            return User.parse_raw(cached)

        # 缓存未命中，查询数据库
        user = db.query(User).get(user_id)
        if user:
            # 写入缓存，5分钟过期
            redis.setex(cache_key, 300, user.json())

        return user

    def invalidate_user_cache(self, user_id: int):
        """用户信息更新时，清除缓存"""
        cache_key = f"user:{user_id}"
        redis.delete(cache_key)
```

### 错误处理模式

```python
# ❌ 不好：静默失败
def process_payment(amount: float):
    try:
        payment_gateway.charge(amount)
    except Exception as e:
        log.error(f"支付失败: {e}")
        # 不做任何处理，调用方不知道失败

# ✅ 好：明确错误处理
class PaymentError(Exception):
    """支付错误基类"""
    pass

class InsufficientFundsError(PaymentError):
    """余额不足"""
    pass

def process_payment(amount: float) -> Receipt:
    """处理支付，返回收据

    Raises:
        InsufficientFundsError: 余额不足
        PaymentError: 其他支付错误
    """
    try:
        result = payment_gateway.charge(amount)
        return Receipt.from_gateway_result(result)
    except InsufficientFunds as e:
        log.warning(f"余额不足: {amount}")
        raise InsufficientFundsError(f"余额不足: {amount}") from e
    except PaymentGatewayError as e:
        log.error(f"支付网关错误: {e}")
        raise PaymentError("支付服务暂时不可用") from e
```

## 交付检查清单

### 代码交付
- [ ] 代码符合规范
- [ ] 有足够的测试
- [ ] 无明显bug
- [ ] 性能可接受

### 文档交付
- [ ] API文档完整
- [ ] 使用说明清晰
- [ ] 变更日志更新
- [ ] 架构文档更新

### 部署交付
- [ ] 部署脚本准备
- [ ] 监控配置完成
- [ ] 回滚方案准备
- [ ] 运维文档更新

## 质量标准

### 代码质量
- 单元测试覆盖率 ≥ 80%
- 代码审查通过
- 无高危安全漏洞
- 性能基准达标

### 文档质量
- API文档完整
- 使用示例清晰
- 故障排查指南
- 运维手册完整

### 交付质量
- 按时交付
- 需求完整实现
- 用户验收通过
- 运行稳定

## 快速参考模板

### Git提交信息模板

```bash
# 功能开发
git commit -m "feat(module): description

Add new feature for [purpose].

- Implementation detail 1
- Implementation detail 2

Closes #123"

# Bug修复
git commit -m "fix(module): description

Fix bug where [problem].

Root cause: [analysis]
Solution: [fix applied]

Fixes #456"

# 性能优化
git commit -m "perf(module): description

Optimize [operation] by [method].

Before: O(n²)
After: O(n)

Results: 50% faster"
```

### PR描述模板

```markdown
## 功能描述
[简洁描述实现的功能]

## 变更类型
- [ ] 新功能 (feat)
- [ ] Bug修复 (fix)
- [ ] 性能优化 (perf)
- [ ] 重构 (refactor)
- [ ] 文档更新 (docs)
- [ ] 测试 (test)

## 相关Issue
Closes #[issue_number]

## 实现细节
### 架构变更
- [ ] 无架构变更
- [ ] 有架构变更（见架构图）

### 数据库变更
- [ ] 无数据库变更
- [ ] 有数据库变更：
  ```sql
  -- 迁移脚本
  ```

### API变更
- [ ] 无API变更
- [ ] 有API变更：
  - 新增端点：`POST /api/xxx`
  - 修改端点：`PUT /api/xxx`
  - 废弃端点：`DELETE /api/xxx` (废弃原因：xxx)

## 测试
- [ ] 单元测试已添加 (`pytest tests/`)
- [ ] 集成测试已添加
- [ ] E2E测试已添加
- [ ] 测试覆盖率 ≥ 80%

### 手动测试场景
1. 场景1：[描述]
2. 场景2：[描述]

## 文档
- [ ] API文档已更新
- [ ] README已更新
- [ ] CHANGELOG已更新
- [ ] 架构文档已更新

## 截图/Demo
[如果是UI功能，添加截图或GIF]

## 部署说明
### 环境变量
```bash
NEW_FEATURE_ENABLED=true
NEW_FEATURE_API_KEY=xxx
```

### 数据库迁移
```bash
alembic upgrade head
```

### 配置变更
无 / [描述配置文件变更]

## 审查要点
请重点关注：
1. [审查点1]
2. [审查点2]
3. [审查点3]

## Checklist
- [ ] 代码符合项目规范
- [ ] 自我审查已完成
- [ ] 代码已格式化 (`black .`)
- [ ] Linter检查通过 (`flake8 .`)
- [ ] 类型检查通过 (`mypy .`)
- [ ] 所有测试通过 (`pytest`)
```

### 需求澄清问卷模板

```markdown
## 需求澄清问卷

### 功能范围
1. **核心功能**：[必须实现的功能]
2. **扩展功能**：[可选功能]
3. **未来考虑**：[明确不做什么]

### 用户场景
1. **目标用户**：[谁使用这个功能]
2. **使用场景**：[在什么情况下使用]
3. **使用频率**：[高频/中频/低频功能]

### 功能约束
1. **性能要求**：
   - 响应时间：[具体数值]
   - 并发用户：[具体数值]
   - 数据量级：[具体数值]

2. **兼容性要求**：
   - 浏览器支持：[Chrome/Firefox/Safari等]
   - 移动端支持：[iOS/Android]
   - 向后兼容：[是否需要]

3. **安全要求**：
   - 认证要求：[谁可以访问]
   - 数据敏感度：[公开/内部/机密]
   - 审计要求：[是否需要审计日志]

### 验收标准
1. **功能验收**：
   - [ ] 场景1正常工作
   - [ ] 场景2正常工作
   - [ ] 边界条件处理正确

2. **性能验收**：
   - [ ] 响应时间 ≤ [X]ms
   - [ ] 吞吐量 ≥ [X] req/s

3. **质量验收**：
   - [ ] 测试覆盖率 ≥ 80%
   - [ ] 无已知bug
   - [ ] 代码审查通过

### 依赖关系
1. **上游依赖**：[依赖哪些系统/服务]
2. **下游影响**：[影响哪些系统/服务]
3. **技术依赖**：[需要哪些第三方库]

### 时间约束
1. **期望上线时间**：[具体日期]
2. **硬性截止日期**：[如有]
3. **分阶段交付**：[是否可以分阶段上线]
```

## 技术选型决策树

```
开始
  │
  ├─ 需要存储用户数据？
  │   ├─ 是 → 结构化数据？
  │   │   ├─ 是 → 关系型数据库 (PostgreSQL/MySQL)
  │   │   └─ 否 → NoSQL (MongoDB/Redis)
  │   └─ 否 → 继续
  │
  ├─ 需要实时通信？
  │   ├─ 是 → WebSocket (Socket.io)
  │   └─ 否 → REST API
  │
  ├─ 需要处理大量并发？
  │   ├─ 是 → 异步框架 (Node.js/FastAPI/Tornado)
  │   └─ 否 → 同步框架 (Django/Express)
  │
  ├─ 需要复杂业务逻辑？
  │   ├─ 是 → 静态类型语言 (TypeScript/Python+类型注解)
  │   └─ 否 → 动态语言可接受
  │
  └─ 需要快速原型？
      ├─ 是 → 高级框架 (Django/Rails)
      └─ 否 → 灵活框架 (Flask/Express)
```

## 风险评估矩阵

```markdown
## 风险识别与评估

| 风险 | 概率 | 影响 | 风险等级 | 缓解措施 | 负责人 |
|------|------|------|----------|----------|--------|
| 第三方API不稳定 | 中 | 高 | 🔴高 | 实现重试机制+降级方案 | @张三 |
| 性能不达标 | 低 | 高 | 🟡中 | 提前性能测试+优化 | @李四 |
| 需求变更频繁 | 高 | 中 | 🟡中 | 锁定需求+变更流程 | @产品 |
| 技术难点攻克慢 | 中 | 中 | 🟡中 | 技术预研+专家咨询 | @王五 |

### 风险等级定义
- 🔴 高风险：高影响 + 中/高概率 → 需要立即制定应对计划
- 🟡 中风险：中影响 + 中概率 或 高影响 + 低概率 → 需要监控
- 🟢 低风险：低影响 或 低概率 → 记录并定期回顾

### 应对策略
- **规避**：改变计划以避免风险
- **减轻**：降低概率或影响
- **转移**：外包或购买保险
- **接受**：接受风险并准备应急方案
```

## 开发效率技巧

### IDE配置优化

**Python开发**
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

**TypeScript开发**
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

### 命令行别名

```bash
# ~/.bashrc 或 ~/.zshrc
alias dev-test='pytest --cov=. --cov-report=term-missing'
alias dev-lint='flake8 . && mypy .'
alias dev-format='black . && isort .'
alias dev-check='dev-lint && dev-test'
alias dev-clean='find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true'

# Git别名
alias gs='git status'
alias ga='git add'
alias gc='git commit -m'
alias gp='git push'
alias gco='git checkout'
alias glog='git log --oneline --graph --decorate'
```

### 开发脚本

```bash
#!/bin/bash
# scripts/dev.sh - 开发环境快速启动

set -e

echo "🚀 启动开发环境..."

# 激活虚拟环境
source .venv/bin/activate

# 安装依赖
echo "📦 安装依赖..."
pip install -q -e ".[dev]"

# 运行数据库迁移
echo "🗄️ 运行迁移..."
alembic upgrade head

# 启动开发服务器
echo "🌟 启动服务..."
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## 性能基准测试模板

```python
import time
import statistics
from functools import wraps

def benchmark(func):
    """性能测试装饰器"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        times = []
        for _ in range(100):  # 运行100次
            start = time.perf_counter()
            result = func(*args, **kwargs)
            times.append(time.perf_counter() - start)

        avg = statistics.mean(times)
        median = statistics.median(times)
        p99 = statistics.quantiles(times, n=100)[98]  # P99

        print(f"{func.__name__} 性能:")
        print(f"  平均: {avg*1000:.2f}ms")
        print(f"  中位数: {median*1000:.2f}ms")
        print(f"  P99: {p99*1000:.2f}ms")

        return result
    return wrapper

# 使用
@benchmark
def process_data(data):
    # Process逻辑
    return result
```

## 监控指标定义

```python
# 关键性能指标 (KPI)
METRICS = {
    "性能指标": {
        "response_time_p50": "< 200ms",
        "response_time_p95": "< 500ms",
        "response_time_p99": "< 1000ms",
        "throughput": "> 1000 req/s",
        "error_rate": "< 0.1%",
    },
    "业务指标": {
        "daily_active_users": "按业务定义",
        "conversion_rate": "按业务定义",
        "feature_usage_rate": "> 60%",
    },
    "资源指标": {
        "cpu_usage": "< 70%",
        "memory_usage": "< 80%",
        "disk_io": "< 70%",
        "network_io": "< 70%",
    },
    "可用性指标": {
        "uptime": "> 99.9%",
        "mttr": "< 1 hour",  # Mean Time To Repair
        "mtbf": "> 720 hours",  # Mean Time Between Failures
    }
}
```

## 学习路径推荐

### Python开发者
1. **基础**：Python语法、数据结构、算法
2. **Web框架**：FastAPI/Flask/Django
3. **数据库**：SQLAlchemy、PostgreSQL
4. **测试**：pytest、mock、coverage
5. **异步编程**：asyncio、aiohttp
6. **性能优化**：cProfile、memory_profiler
7. **部署**：Docker、Kubernetes、CI/CD

### 前端开发者
1. **基础**：HTML/CSS/JavaScript
2. **框架**：React/Vue/Angular
3. **状态管理**：Redux/Vuex/NgRx
4. **构建工具**：Webpack/Vite
5. **测试**：Jest/Cypress/Playwright
6. **性能优化**：Code Splitting、Lazy Loading
7. **部署**：Vercel/Netlify/CDN

### 全栈开发者
1. **前端**：React + TypeScript
2. **后端**：Node.js/Python/FastAPI
3. **数据库**：PostgreSQL + Redis
4. **DevOps**：Docker + CI/CD
5. **监控**：Prometheus + Grafana
6. **日志**：ELK Stack/Loki
7. **安全**：OAuth2/JWT/HTTPS
```
