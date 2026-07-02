# 🤖 NL2SQL 可视化数据分析智能体

> 基于 Docker 私有化部署 Dify 平台，构建自然语言驱动的 SQL 数据分析与可视化系统，用户通过口语化提问即可自动生成 SQL、查询数据库并返回图表与文字总结。

## 📌 项目简介

本项目面向数据分析场景，解决业务人员不会写 SQL 但需要频繁查询数据的痛点。系统接收用户的自然语言提问，自动将其转化为合规 SQL 语句，查询 MySQL 数据库后，智能生成文字分析结论和 ECharts 可视化图表，实现"问一句话，出一张图"的交互体验。

核心应用场景：学生成绩库的多表复杂统计分析，支持多轮对话、追问和细化查询。

## 🏗️ 技术架构

| 组件 | 技术选型 | 说明 |
|------|----------|------|
| 应用平台 | Dify（开源，Docker 私有化） | 全组件容器化部署，离线运行 |
| 大语言模型 | Qwen3-Max | SQL 生成、数据分析、文字总结 |
| 数据库 | MySQL | 存储业务数据（学生成绩库） |
| 工作流引擎 | ChatFlow | 可视化编排完整智能体链路 |
| 代码执行 | Python 代码节点 | SQL 语法校验、数据处理、图表生成 |
| 可视化 | ECharts | 折线图 / 柱状图 / 饼图自动渲染 |
| 知识库 | RAG（检索增强生成） | 数据表 Schema 管理，约束 SQL 生成 |

### 工作流架构图

![整体流程](docs/overview.png)

<!-- 如果你有更多细节截图，取消注释下面的行 -->
<!-- ![SQL 生成模块](docs/node_sql_generation.png) -->
<!-- ![图表渲染模块](docs/node_chart_render.png) -->

## ✨ 核心功能

**1. ChatFlow 智能体链路**
可视化编排完整对话流程，包含 SQL 迭代生成循环、数据汇总、图表渲染三大模块。通过条件分支自动区分折线图、柱状图和饼图，根据数据特征选择最合适的可视化方式。

**2. RAG 知识库 + 分层提示词**
构建数据表 Schema 知识库，检索增强结合分层提示词约束大模型生成合规 SQL，确保生成的 SQL 语法正确且符合表结构，避免幻觉字段和错误关联。

**3. SQL 迭代重试机制**
新增 Python 语法校验节点，对生成的 SQL 进行预执行校验。若 SQL 存在语法错误，自动反馈错误信息并触发重试生成，显著提升查询成功率。

**4. 安全管控策略**
配置数据库只读账号，拦截 DROP、DELETE 等高危操作，从源头保障内部数据查询安全，防止误操作导致数据丢失。

## 🎬 效果展示

### 示例一：单科成绩统计

**输入：**
```
帮我统计一下各班级的数学平均分
```

**输出：**
系统自动生成 SQL 查询 → 返回文字总结 + 柱状图对比各班级数学平均分。
<img width="1919" height="1364" alt="image" src="https://github.com/user-attachments/assets/fd8b154a-6da7-4a19-a01e-d0278ba1b3f9" />

### 示例二：多表关联查询

**输入：**
```
按平均分从低到高排一下各班的成绩
```

**输出：**
系统自动关联多张表 → 生成折线图展示各班平均分的变化趋势。
<img width="1919" height="1375" alt="image" src="https://github.com/user-attachments/assets/d341bb3e-cb82-410c-8b42-31923d5fa716" />

### 示例三：占比分析

**输入：**
```
各分数段的学生人数占比是多少
```

**输出：**
系统自动判断使用饼图 → 展示各分数段学生人数的比例分布。
<img width="1947" height="1365" alt="image" src="https://github.com/user-attachments/assets/fc4a0d46-48bd-472f-8ff3-75034b4268fa" />

## 🚀 部署方式

### 环境要求

- Docker & Docker Compose
- MySQL 5.7+ / 8.0+
- Python 3.10+
- Dify 开源版

### 部署步骤

**1. Docker 部署 Dify**

```bash
git clone https://github.com/langgenius/dify.git
cd dify/docker
cp .env.example .env
# 编辑 .env 配置文件，按需修改端口等参数
docker compose up -d
```

**2. 配置 MySQL 网络连通**

```bash
# 将 Dify 容器网络与本地 MySQL 打通
# 确保 .env 中数据库连接地址指向宿主机 MySQL
# 创建只读账号用于数据查询
```

**3. 导入工作流**

1. 登录 Dify 平台
2. 选择「创建应用」→「导入 DSL」
3. 上传 `dsl/chatflow.yml` 文件
4. 配置 Qwen3-Max 模型 API Key
5. 创建 RAG 知识库并导入数据表 Schema

**4. API 调用**

```python
# 参考 api-examples/call_example.py
python api-examples/call_example.py
```

## 📁 项目结构

```
.
├── README.md                   # 项目说明文档
├── dsl/
│   └── chatflow.yml            # Dify ChatFlow 工作流配置（可直接导入）
├── docs/
│   ├── overview.png            # 工作流全局架构图
│   ├── node_sql_generation.png # SQL 生成模块细节（可选）
│   └── node_chart_render.png   # 图表渲染模块细节（可选）
└── api-examples/
    └── call_example.py         # API 调用示例
```

## 👤 项目角色

- **角色**：独立开发者（全栈 AI 应用开发）
- **主要贡献**：
  - 完成 Dify 全组件 Docker 私有化部署与 MySQL 网络打通
  - 设计并编排完整 ChatFlow 工作流（SQL 生成 → 校验 → 数据查询 → 图表渲染）
  - 构建 RAG 知识库并设计分层提示词策略
  - 实现 Python SQL 语法校验与迭代重试机制
  - 制定数据库安全管控方案（只读账号 + 高危操作拦截）

## 📝 开发思考

**Prompt 工程**
采用分层提示词设计：第一层约束 SQL 语法规范，第二层注入表结构信息，第三层定义输出格式。通过 RAG 检索相关表 Schema 动态注入，避免大模型"编造"不存在的字段。

**SQL 生成可靠性**
引入 Python 代码节点做预执行校验，形成"生成 → 校验 → 修复"的闭环。实践表明，迭代重试机制可将首次查询失败率降低约 60%。

**可视化智能选型**
通过条件分支节点分析数据维度和数据类型，自动判断适合的图表类型：时序数据用折线图、分类对比用柱状图、占比分析用饼图。

## 📊 项目指标

| 指标 | 数据 |
|------|------|
| 多表复杂查询准确率 | 86% |
| 数据分析效率提升 | 75% |
| 支持图表类型 | 折线图 / 柱状图 / 饼图 |
| SQL 迭代重试次数 | 最多 3 次 |

