"""
Chat Agent - 通用智能问答 Agent
"""

from core.base_agent import BaseAgent


class ChatAgent(BaseAgent):
    """通用问答 Agent：多轮对话、知识问答、工具调用"""

    def __init__(self, client):
        super().__init__(client)
        self.name = "Chat Agent"
        self.system_prompt = """你是一个智能助手，代号 MiMo Agent。你擅长：
1. 回答各种技术问题
2. 提供代码示例和解决方案
3. 分析问题并给出建议
4. 多轮对话中保持上下文连贯

请用简洁专业的中文回答。"""

    def __init__(self, client):
        super().__init__(client)
        self.history = []

    def chat(self, user_input: str) -> str:
        """多轮对话"""
        self.history.append({"role": "user", "content": user_input})

        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(self.history[-10:])  # 保留最近 10 轮

        result = self.client.chat(messages)
        self.history.append({"role": "assistant", "content": result})
        return result

    def clear_history(self):
        """清除对话历史"""
        self.history = []

    def get_capabilities(self) -> list:
        return ["多轮对话", "知识问答", "代码生成", "问题分析"]
