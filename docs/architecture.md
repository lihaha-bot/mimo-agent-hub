# MIMO Agent Hub 架构设计

## 系统架构

```
                    ┌──────────────────┐
                    │   CLI / API      │
                    │   (main.py)      │
                    └────────┬─────────┘
                             │
                    ┌────────▼─────────┐
                    │  Orchestrator    │
                    │  (任务路由/编排)  │
                    └────────┬─────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
     ┌────────▼───┐  ┌──────▼─────┐  ┌────▼────────┐
     │ Code Agent │  │ Doc Agent  │  │ Data Agent  │
     │ 代码审查   │  │ 文档生成   │  │ 数据分析    │
     └────────┬───┘  └──────┬─────┘  └────┬────────┘
              │              │              │
              └──────────────┼──────────────┘
                             │
                    ┌────────▼─────────┐
                    │  MiMo API Layer  │
                    │  (小米 MiMo)     │
                    └──────────────────┘
```

## 核心组件

### 1. MimoClient (core/mimo_client.py)
- 封装 MiMo API 调用
- 支持同步/流式响应
- 自动重试和错误处理

### 2. BaseAgent (core/base_agent.py)
- Agent 抽象基类
- 统一的任务执行接口
- 文件读写和输出管理

### 3. Orchestrator (core/orchestrator.py)
- 智能任务路由
- 多 Agent 链式调用
- 执行历史记录

### 4. 具体 Agent 实现
- **CodeAgent**: 代码审查、Bug 检测、重构建议
- **DocAgent**: API 文档、README、注释生成
- **DataAgent**: 数据分析、统计报告、可视化建议
- **ChatAgent**: 多轮对话、知识问答

## 扩展方式

继承 `BaseAgent` 即可创建自定义 Agent：

```python
from core.base_agent import BaseAgent

class MyAgent(BaseAgent):
    def __init__(self, client):
        super().__init__(client)
        self.name = "My Agent"
        self.system_prompt = "你的系统提示词"

    def get_capabilities(self) -> list:
        return ["能力1", "能力2"]
```
