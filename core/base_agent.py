"""
Base Agent - 所有 Agent 的基类
"""

from abc import ABC, abstractmethod
from typing import Optional
from core.mimo_client import MimoClient


class BaseAgent(ABC):
    """Agent 基类"""

    def __init__(self, client: MimoClient):
        self.client = client
        self.name = self.__class__.__name__
        self.system_prompt = "你是一个专业的 AI 助手。"

    def run(self, task: str, file_path: Optional[str] = None,
            output: Optional[str] = None, **kwargs) -> str:
        """执行任务"""
        messages = [{"role": "system", "content": self.system_prompt}]

        # 读取文件内容
        file_content = ""
        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    file_content = f.read()
            except Exception as e:
                return f"[Error] 读取文件失败: {e}"

        # 构建用户消息
        user_msg = task
        if file_content:
            user_msg = f"{task}\n\n--- 文件内容 ---\n```\n{file_content}\n```"

        messages.append({"role": "user", "content": user_msg})

        # 调用 MiMo
        result = self.client.chat(messages)

        # 输出到文件
        if output:
            try:
                with open(output, "w", encoding="utf-8") as f:
                    f.write(result)
            except Exception as e:
                return f"{result}\n\n[Warning] 写入输出文件失败: {e}"

        return result

    @abstractmethod
    def get_capabilities(self) -> list:
        """返回 Agent 能力列表"""
        pass
