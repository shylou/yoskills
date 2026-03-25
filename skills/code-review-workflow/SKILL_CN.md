# Code Review Workflow

自动化代码审查工作流，在代码修改后进行全面的代码质量检查、评分和优化建议。

## 首次响应契约

加载该技能后的第一条响应，必须先建立轻量审查上下文，再给出深度结论。

- 不要直接跳到代码质量结论。
- 不要在没有审查证据前直接建议优化。
- 先解析 helper 路径，运行 `project-scan.sh` 与 `review-prep.sh`。
- 标准符合性默认是 review 的内建维度。
- 只有在标准问题很多、语言特定规范占主导，或用户明确要求严格规范审查时，才显式调用 `code-standards-checker` 做更深一层检查。

## ⚠️ 执行要求

当调用此技能时，必须按照以下工作流程执行：

1. **收集轻量审查上下文**
2. **执行代码审查**并生成分数（0-100分）
3. **做出智能决策**，根据分数决定后续操作（见下方"智能决策"部分）
4. **推荐下一步** - 建议 code-optimizer 或询问用户
5. **绝不中途停止** - 必须以明确下一步结束

**不要只报告问题就停止。** 必须给出明确的后续建议。

## 适用场景

- 代码修改后需要质量检查
- 提交代码前进行审查
- 重构后验证代码质量
- 优化后检查改进效果
- 需要客观的代码质量评分

## 使用方式

### 方式1: 全面代码审查（推荐）

```
请审查以下代码的全面质量：

[粘贴代码或指定文件路径]

审查内容：
- 标准符合性检查
- 优化潜力分析
- 代码质量评估
- 自动改进建议
```

### 方式2: 指定文件审查

```
请审查这些文件：
- src/gateway.ts
- src/router.ts
- src/auth.ts

进行全面的代码质量审查
```

### 方式3: 带配置的审查

```
请审查代码，使用严格模式：
[代码]

配置要求：
- 严格模式（高阈值）
- 必须通过标准检查
- 详细的问题报告
```

### 方式4: 快速审查

```
快速审查这段代码的质量：
[代码]

只做基本检查，不需要优化
```

## 工作流程

本技能执行以下步骤：

### 0. 收集低成本审查事实

在深入审查前，先做轻量信息收集：

1. 解析 helper 路径。
   - 优先使用 `$HOME/.claude/skills/.yoskills/scripts/`
   - 其次使用 `$HOME/.codex/skills/.yoskills/scripts/`
   - 仅在 `yoskills` 仓库内工作时，使用 `./scripts/`
2. 运行：
   - `project-scan.sh --format json`
   - `review-prep.sh --format json`
3. 如果本次审查是严格模式、规范问题占主导，或明显依赖语言特定规范，再显式调用 `code-standards-checker`，并把结果并入最终审查结论。

### 1. 用户确认
```
代码修改完成
    ↓
询问: 需要运行代码审查吗？
    ↓
用户选择 Yes/No
```

### 2. 执行审查
```
标准符合性检查 (30%)
    ↓
优化潜力分析 (25%)
    ↓
代码质量评估 (35%)
    ↓
测试覆盖率评估 (10%)
    ↓
评分聚合 (0-100分)
```

### 3. 智能决策（关键 - 必须执行）

生成审查报告后，**必须根据分数采取行动**：

| 分数范围 | 操作 | 执行的命令 |
|---------|------|-----------|
| 0-49 | 🔴 **强烈建议优化** | 推荐 `/skill code-optimizer` |
| 50-69 | 🟠 **建议优化** | 推荐 `/skill code-optimizer` |
| 70-84 | 🟡 **询问用户** | "Score: XX/100. Run optimization? (y/n)" |
| 85-100 | 🟢 **继续测试** | "代码质量优秀。可以进行测试。" |

**重要**：这一步决策是**必须的**。总是以适当的行动结束审查。

### 4. 输出报告（必须包含下一步）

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
    • [列出优点]

  Weaknesses:
    • [列出缺点]

  Recommendations:
    • [列出建议]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## 下一步（必须包含此部分）

[根据分数，包含以下之一:]

### 对于 0-69 分（🔴🟠 自动优化）：
Score: XX/100 requires optimization.

Recommended next step: `/skill code-optimizer`
[Execute: /skill code-optimizer]

### 对于 70-84 分（🟡 询问用户）：
Score: XX/100 - Good quality with optional improvements available.

Run code optimization? (y/n)
[If yes: Execute /skill code-optimizer]
[If no: "Proceeding with current code quality."]

### 对于 85-100 分（🟢 优秀）：
Score: XX/100 - Excellent code quality!

✅ Ready for testing and deployment.
```

## 评分系统

### 分数组成

```
总分 = 标准符合性(30%) + 优化潜力(25%) + 代码质量(35%) + 测试覆盖率(10%)

范围: 0-100分
```

### 分数等级

| 分数 | 等级 | 状态 | 操作 |
|------|------|------|------|
| 85-100 | 🟢 Excellent | 优秀 | 继续测试 |
| 70-84 | 🟡 Good | 良好 | 询问用户 |
| 50-69 | 🟠 Fair | 一般 | 自动优化 |
| 0-49 | 🔴 Poor | 差 | 自动优化 |

### 审查维度

### 1. 标准符合性 (30分)
- 代码规范检查
- 命名规范
- 格式规范
- 最佳实践

### 2. 优化潜力 (25分)
- 性能优化机会
- 算法复杂度
- 数据结构选择
- 缓存策略

### 3. 代码质量 (35分)
- 功能完整性
- 可维护性
- 安全性
- 错误处理

### 4. 测试覆盖率 (10分)
- 单元测试
- 集成测试
- 边界测试
- 文档完整性

## 配置选项

### 审查模式

```yaml
# 严格模式（高要求）
strict:
  thresholds:
    critical: 70
    requiresOptimization: 85
    excellent: 95
  maxOptimizationRounds: 5

# 标准模式（推荐）
standard:
  thresholds:
    critical: 50
    requiresOptimization: 70
    excellent: 85
  maxOptimizationRounds: 3

# 宽松模式（快速）
lenient:
  thresholds:
    critical: 40
    requiresOptimization: 60
    excellent: 75
  maxOptimizationRounds: 1
```

### 整改分类

```yaml
remediation:
  safeHandoffToCodeOptimizer: true
  categories:
    - formatting      # 格式化清理
    - imports         # 导入整理
    - deadCode        # 死代码删除
    - simpleRefactors # 不改变行为的简单重构
```

## 输出格式

### 简洁输出（默认）

```
📊 Code Review Summary

  Overall Score: 78/100 (Good Quality)

  ✅ 所有关键检查通过
  ✅ 0个关键问题

  建议: 继续测试
```

### 详细输出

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
    ✓ 代码结构清晰
    ✓ 命名规范
    ✓ 错误处理完善

  Weaknesses:
    ✗ 部分函数过长（>50行）
    ✗ 缺少类型注解
    ✗ 未使用导入

  Recommendations:
    • 提取长函数为子函数
    • 添加完整的类型注解
    • 清理未使用的导入

  Optimization Plan:
    • Safe handoff to code-optimizer: 2 issues
    • Manual fixes: 3 issues
    • Estimated effort: 10 minutes
```

## 使用示例

### 示例1: 审查单个文件

```
请审查 src/gateway.ts 文件的代码质量
```

### 示例2: 审查多个文件

```
请审查以下文件的代码质量：
- src/gateway.ts
- src/router.ts
- src/auth.ts
- src/session.ts
```

### 示例3: 审查代码片段

```
请审查这段代码的质量：

```typescript
async function processRequest(req: Request) {
  const user = await getUser(req.userId);
  if (!user) {
    throw new Error('User not found');
  }
  const data = await fetchData(user.id);
  return transform(data);
}
```

进行全面的代码质量分析
```

### 示例4: 严格模式审查

```
请使用严格模式审查代码：

src/payment.ts

要求：
- 必须通过所有检查
- 任何问题都要报告
- 提供详细的优化建议
```

### 示例5: 快速检查

```
快速检查这段代码：
[代码]

只报告关键问题，不需要详细分析
```

### 示例6: 完整工作流程（审查 → 优化）

此示例展示从代码审查到优化的完整工作流程：

**步骤1: 用户请求代码审查**
```
请审查我的项目的代码质量
```

**步骤2: 代码审查工作流执行并生成报告**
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

## 下一步

Score: 65/100 requires optimization.

建议进行优化。
```

**步骤3: 自动调用 code-optimizer**
```
/skill code-optimizer
```

**步骤4: Code-optimizer 创建任务文件并执行优化**
```
🔍 Checking for existing tasks...
📝 No existing task found for project 'myproject'
📄 Creating new task: co_myproject_main_20260320.md

Starting code optimization...
```

## 最佳实践

### 何时使用审查

✅ **推荐使用**:
- 代码提交前
- 重构完成后
- 重要功能开发
- 代码审查前

❌ **可以跳过**:
- 测试代码
- 原型代码
- 文档修改
- 简单格式调整

### 审查频率建议

- **大型重构**: 每个阶段完成后
- **功能开发**: 功能完成后
- **Bug修复**: 修复完成后
- **日常开发**: 每天或每次提交前

### 与其他工具集成

本工作流可以与以下工具结合使用：
- Git hooks (pre-commit)
- CI/CD 流水线
- 代码审查平台 (GitHub PR, GitLab MR)
- IDE 插件

## 技术细节

### 支持的语言

- TypeScript / JavaScript
- Python
- Java
- Go
- C / C++
- Rust
- Shell
- YAML / JSON

### 性能考虑

| 代码规模 | 文件数 | 预计耗时 |
|---------|-------|---------|
| 小型 | 1-5 | 30秒-1分钟 |
| 中型 | 5-20 | 1-2分钟 |
| 大型 | 20+ | 2-5分钟 |

### 限制说明

- 需要代码可访问（文件路径或代码片段）
- 大型项目可能需要较长时间
- 某些语言的支持可能有限
- 依赖于代码的上下文完整性

## 故障排除

### 问题1: 审查失败

**可能原因**:
- 代码无法访问
- 文件路径错误
- 语言不支持

**解决方案**:
- 检查文件路径是否正确
- 确认代码语言是否支持
- 提供代码片段而非文件路径

### 问题2: 评分不准确

**可能原因**:
- 缺少上下文
- 代码不完整
- 配置不合适

**解决方案**:
- 提供完整的代码上下文
- 调整审查模式（严格/标准/宽松）
- 添加更多的相关文件

### 问题3: 建议不适用

**可能原因**:
- 项目特定规范
- 业务逻辑限制
- 架构约束

**解决方案**:
- 根据项目情况调整建议
- 考虑实际业务需求
- 权衡建议的可行性

## 相关技能集成

### 自动技能调用

此技能根据审查结果自动调用其他技能：

| 审查分数 | 操作 | 技能命令 |
|---------|------|---------|
| 0-69 | 自动优化 | `/skill code-optimizer` |
| 70-84 | 询问用户，然后优化（如果 yes） | `/skill code-optimizer` |
| 85-100 | 完成 - 无需优化 | - |

### 如何调用 Code Optimizer

当需要优化时，使用此确切格式：

```
Score: XX/100 requires optimization.

Recommended next step: /skill code-optimizer
```

然后建议调用该技能以继续工作流程。

### 相关技能

- **code-standards-checker**: 当标准规范问题占主导时，做更细致的规范检查
- **code-optimizer**: 深度的代码优化指南

## 进阶使用

### 与 Git 集成

```bash
# Pre-commit hook
git diff --cached --name-only | xargs code-review-workflow

# 检查最近修改
git diff HEAD~1 --name-only | xargs code-review-workflow
```

### 与 CI/CD 集成

```yaml
# GitHub Actions
- name: Code Review
  run: |
    npx code-review-workflow src/
```

### 批量审查

```bash
# 审查整个项目
code-review-workflow --mode standard src/

# 审查特定目录
code-review-workflow --mode strict src/core/
```

## 更新日志

### v1.0.0 (2026-03-20)
- 初始版本
- 支持多语言代码审查
- 智能评分系统
- 自动优化建议
- 用户友好的交互

---

**使用此技能进行代码审查，确保代码质量符合标准！**
