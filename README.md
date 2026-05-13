# 🤖 MIMO Agent Hub

> 基于小米 MiMo 大模型的 AI Agent 工作流平台，覆盖代码审查、文档生成、数据分析、智能问答等场景。

[![MiMo](https://img.shields.io/badge/Powered%20by-MiMo-orange)](https://mimo.xiaomi.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## ✨ 项目亮点

- **多 Agent 架构**：不同任务由专属 Agent 处理，各司其职
- **MiMo 深度集成**：利用 MiMo 模型的推理、代码、多模态能力
- **开箱即用**：CLI + API 双模式，5 分钟启动
- **可扩展**：轻松添加自定义 Agent 模块

## 🏗️ 架构

```
┌─────────────────────────────────────┐
│           MIMO Agent Hub            │
├──────────┬──────────┬───────────────┤
│  Code    │  Doc     │  Data         │
│  Agent   │  Agent   │  Agent        │
├──────────┴──────────┴───────────────┤
│         Agent Orchestrator          │
├─────────────────────────────────────┤
│       MiMo Model API Layer          │
└─────────────────────────────────────┘
```

## 🚀 快速开始

```bash
# 克隆项目
git clone https://github.com/YOUR_USERNAME/mimo-agent-hub.git
cd mimo-agent-hub

# 安装依赖
pip install -r requirements.txt

# 配置 API Key
cp .env.example .env
# 编辑 .env 填入你的 MiMo API Key

# 运行
python main.py --task "帮我审查这段代码" --file example.py
```

## 📦 Agent 模块

### 1. Code Agent — 智能代码审查
- 代码质量分析 + 优化建议
- 安全漏洞检测
- 自动生成重构方案

### 2. Doc Agent — 文档自动生成
- 从代码自动生成 API 文档
- README / CHANGELOG 智能撰写
- 多语言文档翻译

### 3. Data Agent — 数据分析助手
- CSV/JSON 数据智能分析
- 自动生成可视化图表
- 数据洞察报告

### 4. Chat Agent — 通用问答
- 多轮对话上下文记忆
- 知识库检索增强 (RAG)
- 工具调用能力

## 📖 使用示例

```python
from agents import CodeAgent, DocAgent, DataAgent

# 代码审查
agent = CodeAgent(model="mimo-v2-pro")
result = agent.review("src/main.py")
print(result.report)

# 文档生成
doc_agent = DocAgent(model="mimo-v2-pro")
docs = doc_agent.generate_api_docs("src/")
docs.export("docs/api.md")

# 数据分析
data_agent = DataAgent(model="mimo-v2-pro")
insight = data_agent.analyze("data/sales.csv")
insight.show_chart()
```

## 🛠️ 技术栈

- **Python 3.10+**
- **MiMo API** — 大模型推理
- **FastAPI** — REST API 服务
- **Rich** — 终端美化输出
- **Pandas + Matplotlib** — 数据处理与可视化

## 📄 License

MIT License
