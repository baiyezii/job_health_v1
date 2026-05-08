# CareerPilot

> **版本**：1.0 原型（Proof of Concept）  
> **定位**：面向高压求职期的「求职规划 × 身心健康 × 执行监督 × 日复盘」多智能体编排系统。

CareerPilot 将自然语言需求转化为可执行的每日计划与健康建议，并通过 LangGraph 工作流串联多个领域 Agent，最终输出结构化综合报告。当前实现侧重**可演示的端到端链路**与**清晰的工程骨架**，便于在开源社区中迭代为可观测、可评估、可治理的生产级系统。

---

## 项目背景

求职准备期普遍存在三类痛点：**目标与节奏难以落地**（计划空泛、缺少拆解）、**身心状态被忽视**（焦虑、作息与恢复缺乏系统建议）、**缺少闭环**（计划与执行、反思之间断裂）。CareerPilot 尝试用多 Agent 分工与图编排，在同一对话上下文中把「规划—关怀—监督—复盘」串成一条链，为后续接入简历库、面经、日历与健康数据等真实信源预留扩展面。

本仓库为 **v1.0 原型**：业务规则与意图路由以简化启发式为主，LLM 输出未做完整的事实校验与对抗性测试，**不适合直接作为医疗或职业决策依据**。

---

## 核心功能

| 能力 | 说明 |
|------|------|
| **意图调度** | 根据用户输入粗分类任务类型（求职 / 健康 / 复盘 / 综合），驱动 LangGraph 条件分支与并行分支。 |
| **求职规划 Agent** | 基于 LangChain 提示词与可选 Tool，生成可执行的求职备考与待办线索。 |
| **身心健康 Agent** | 针对高压期的作息、情绪与恢复给出建议性文案（非医疗诊断）。 |
| **进度监督 Agent** | 对任务数量与完成度做占位式统计与提醒，为接入真实打卡/日历数据留出接口。 |
| **复盘报告 Agent** | 汇总各节点产出，生成 Markdown 风格综合报告并写入本地 SQLite 历史。 |
| **REST API** | FastAPI 暴露 `/api/v1/agent/run` 与 `/api/v1/agent/history`，供 Web 或自动化脚本调用。 |
| **简易前端** | Vue 3 + Element Plus 调用后端，用于演示与手工验收。 |

---

## 系统架构

### 逻辑分层

```mermaid
flowchart TB
  subgraph Client["客户端"]
    FE[Vue 3 前端]
  end

  subgraph API["服务层"]
    FA[FastAPI 应用]
    RT[路由 /api/v1/agent]
  end

  subgraph Orchestration["编排层"]
    LG[LangGraph StateGraph]
    CTRL[Controller 意图路由]
    PAR[Parallel 扇出]
  end

  subgraph Agents["领域 Agent"]
    JP[Job Plan]
    HM[Health Manager]
    MON[Monitor]
    REV[Review]
  end

  subgraph Data["数据与配置"]
    MEM[(SQLite 记忆)]
    CFG[pydantic-settings / .env]
  end

  FE -->|HTTP POST| RT
  RT --> FA
  FA --> LG
  LG --> CTRL
  CTRL -->|条件边| JP
  CTRL -->|条件边| HM
  CTRL --> PAR
  PAR --> JP
  PAR --> HM
  JP --> MON
  HM --> MON
  MON --> REV
  REV --> MEM
  CFG --> JP
  CFG --> HM
  CFG --> REV
```

### 单次请求在图中的流转（简化）

```mermaid
flowchart LR
  A[用户输入] --> B[Controller\n意图分类]
  B --> C{task_type}
  C -->|job| D[Job Plan]
  C -->|health| E[Health]
  C -->|review| H[Review]
  C -->|both| F[并行 Job + Health]
  F --> D
  F --> E
  D --> G[Monitor]
  E --> G
  G --> H
  H --> I[final_report +\nSQLite 历史]
```

---

## 技术栈

- **后端**：Python 3、FastAPI、Uvicorn  
- **Agent / LLM**：LangChain、LangGraph、`langchain-openai`（兼容 OpenAI API 形态的多厂商网关）  
- **持久化**：SQLite（轻量历史表）  
- **前端**：Vue 3、Vite、Element Plus、Axios  

依赖见仓库根目录 `requirements.txt` 与 `frontend/package.json`。

---

## 仓库结构

```
agent/
├── backend/                 # 后端服务（建议从本目录启动）
│   ├── main.py              # FastAPI 入口
│   ├── api/routes.py        # REST 路由
│   ├── graph/builder.py     # LangGraph 构建与编译
│   ├── agents/              # 各节点 Agent 实现
│   ├── core/                # 状态、工具、记忆、异常
│   ├── config/settings.py   # 环境配置
│   └── utils/logger.py
├── frontend/                # Vue 演示界面
│   └── src/App.vue
├── requirements.txt
└── README.md
```

---

## 快速开始

### 1. 环境变量

在 `backend/` 下创建 `.env`（或在运行环境中导出变量），至少包含：

```env
LLM_API_KEY=your_api_key
LLM_BASE_URL=https://api.deepseek.com/v1
LLM_MODEL=deepseek-chat
```

### 2. 安装并启动后端

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r ../requirements.txt
python main.py
```

服务默认监听 `http://0.0.0.0:8000`。根路径返回健康提示。

### 3. 安装并启动前端

```bash
cd frontend
npm install
npm run dev
```

在 `App.vue` 中将 API 地址改为你的后端地址（默认可为 `http://127.0.0.1:8000`）。

### 4. 调用示例

- `POST /api/v1/agent/run?user_id=demo&user_input=...` — 执行完整图  
- `GET /api/v1/agent/history?user_id=demo` — 查询近期历史  

---

## Roadmap（面向工业化的演进）

| 阶段 | 方向 | 说明 |
|------|------|------|
| **v1.x** | 可观测与质量基线 | 结构化日志、请求 ID、基础指标；对 LLM 输出做 JSON Schema / 解析器约束；单元测试与 API 契约测试。 |
| **v2.0 — RAG** | 检索增强生成 | 接入向量库与文档管线（简历、JD、面经、个人笔记）；混合检索、重排序、引用溯源与「不知道就拒绝」策略，降低幻觉与杜撰风险。 |
| **v2.0 — LangGraph 深化** | 图级能力 | 人机回环（HITL）、检查点与断点续跑、子图模块化、动态工具选择；并行分支与汇聚节点的形式化语义与状态归约策略。 |
| **v2.0 — 平台化** | 安全与运维 | 鉴权与多租户、密钥托管、速率限制；从单机 SQLite 迁移至托管数据库；异步任务队列与流式 SSE/WebSocket 推送。 |

---

## 局限性与合规说明

- v1.0 **不包含**医疗资质与健康数据合规设计；健康相关输出仅为一般性建议，不能替代专业医疗意见。  
- 意图识别为关键词级启发式，多语言与复杂意图需要升级为分类模型或 LLM 结构化路由。  
- 生产环境需收紧 CORS、校验输入、审计 LLM 调用与成本。

---

## 模块化演进建议（从脚本到工程）

当前 `backend/` 已具备 **api / graph / agents / core / config** 的分层雏形，若要更接近严肃工程而非「单文件脚本」，建议按以下方向演进（无需一次做完，可按 PR 粒度落地）：

1. **包名与导入路径**：将 `backend` 作为可安装包（`pyproject.toml` + `careerpilot` 命名空间），统一为 `from careerpilot.agents...`，避免以脚本工作目录隐式解析 `api`、`graph` 等顶层模块。  
2. **依赖注入**：`ChatOpenAI`、各 `ChatPromptTemplate` 与 chain 的构造从 Agent 模块顶层移到 **工厂函数或 lifespan**，由 `settings` 注入，便于测试时替换为 fake LLM。  
3. **领域边界**：`agents/` 内每个文件只保留「节点函数 + 纯业务逻辑」；共享的 LLM 客户端、prompt 版本、输出解析器放入 `services/llm.py` 或 `agents/base.py`。  
4. **API 层 DTO**：用 Pydantic 模型定义请求体（POST JSON）与响应体，替代仅 `Query` 传参，并集中做校验与错误码映射。  
5. **持久化抽象**：为 `AgentMemory` 定义协议接口（`Protocol`），SQLite 作为默认实现，便于切换 Postgres 或仅内存实现跑测试。  
6. **图构建与路由**：将 `route_by_task_type` 与边定义抽至 `graph/routing.py` 或 `graph/nodes.py`，`builder.py` 只负责组装；为 LangGraph 的并行汇聚编写**明确的状态归约**与单测，避免「能跑但语义含糊」。  
7. **前端**：按 `api/`、`components/`、`views/` 拆分；API base URL 来自环境变量（`.env` + `import.meta.env`），避免硬编码 `127.0.0.1`。  
8. **工程元数据**：补充 `pyproject.toml`、`Makefile` 或 `nox`/`tox`、`.github/workflows` 做 lint + 最小 API 测试，与 README 中的 Roadmap 对齐。

---

## 许可证

若尚未选定许可证，建议在首次公开发布前补充 `LICENSE` 文件（例如 MIT 或 Apache-2.0）。

---

## 结项感悟（v1.0）

完成 CareerPilot v1.0 原型后，我更清楚地看到「能跑通演示」与「能长期运行」之间的鸿沟：当前链路在编排上有 LangGraph 的骨架，却在意图理解、证据约束与可观测性上仍停留在脚本式思维——模型可以流畅生成文本，但系统仍难以回答「依据是什么、失败从哪一步追溯、如何持续评估质量」。我接受 v1.0 在 RAG、状态机完备性与治理上的局限，并把它们视为必须偿还的技术债，而不是用形容词掩盖过去。面向 v2.0，我希望把系统推向真正的工业化路径：用检索与引用把生成锚定在用户事实之上，用 LangGraph 的检查点、子图与人机回环把流程变成可审计、可恢复、可迭代的控制平面，再配合评测集与线上监控，让 CareerPilot 从「一次对话的惊喜」进化为「可托付的日常副驾驶」。这条路很长，但 v1.0 的意义正在于诚实标定起点。

---

## 致谢

感谢 LangChain / LangGraph 与 FastAPI、Vue 等开源生态；本项目部分代码与文案在原型阶段借助 AI 辅助生成，已在文档与 Roadmap 中对能力与边界作如实说明，欢迎 Issue 与 PR 共同推进 v2.0。
