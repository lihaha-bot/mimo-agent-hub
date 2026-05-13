"""
Code Agent - 智能代码审查与优化 Agent
"""

from core.base_agent import BaseAgent


class CodeAgent(BaseAgent):
    """代码审查 Agent：分析代码质量、发现 Bug、提供优化建议"""

    def __init__(self, client):
        super().__init__(client)
        self.name = "Code Agent"
        self.system_prompt = """你是一个资深的代码审查专家。你的职责是：
1. 分析代码质量，指出潜在问题
2. 发现安全漏洞和性能瓶颈
3. 提供具体的重构建议和代码示例
4. 遵循最佳实践和设计模式

请用中文回答，格式清晰，给出具体的代码修改建议。"""

    def review(self, file_path: str) -> str:
        """审查代码文件"""
        return self.run(task="请全面审查这段代码，包括：质量、安全性、性能、可维护性", file_path=file_path)

    def refactor(self, file_path: str) -> str:
        """重构建议"""
        return self.run(task="请分析这段代码并提供重构方案，保持功能不变的同时提升代码质量", file_path=file_path)

    def explain(self, file_path: str) -> str:
        """代码解释"""
        return self.run(task="请详细解释这段代码的功能、逻辑流程和关键设计决策", file_path=file_path)

    def get_capabilities(self) -> list:
        return ["代码审查", "Bug 检测", "安全分析", "重构建议", "代码解释"]
