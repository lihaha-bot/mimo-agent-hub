"""
Agent 编排器 - 协调多个 Agent 协作完成复杂任务
"""

from typing import Optional


class Orchestrator:
    """多 Agent 编排器，支持任务分解和链式调用"""

    def __init__(self):
        self.agents = {}
        self.history = []

    def register(self, name: str, agent):
        """注册 Agent"""
        self.agents[name] = agent

    def route(self, task: str) -> str:
        """根据任务内容自动路由到合适的 Agent"""
        task_lower = task.lower()

        keywords = {
            "code": ["代码", "code", "review", "审查", "重构", "refactor", "bug", "修复"],
            "doc": ["文档", "doc", "readme", "api", "注释", "comment", "翻译"],
            "data": ["数据", "data", "csv", "分析", "图表", "chart", "可视化"],
        }

        for agent_name, kws in keywords.items():
            if any(kw in task_lower for kw in kws):
                return agent_name

        return "chat"

    def run(self, task: str, file_path: Optional[str] = None) -> str:
        """执行任务"""
        agent_name = self.route(task)
        agent = self.agents.get(agent_name)

        if not agent:
            return f"[Error] 未找到 Agent: {agent_name}"

        result = agent.run(task=task, file_path=file_path)
        self.history.append({
            "task": task,
            "agent": agent_name,
            "result": result[:200],
        })
        return result

    def chain(self, task: str, steps: list) -> str:
        """链式调用多个 Agent"""
        context = task
        for step in steps:
            agent = self.agents.get(step)
            if not agent:
                return f"[Error] 未找到 Agent: {step}"
            context = agent.run(task=context)
        return context
