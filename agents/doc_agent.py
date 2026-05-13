"""
Doc Agent - 智能文档生成 Agent
"""

from core.base_agent import BaseAgent


class DocAgent(BaseAgent):
    """文档生成 Agent：自动从代码生成 API 文档、README、注释"""

    def __init__(self, client):
        super().__init__(client)
        self.name = "Doc Agent"
        self.system_prompt = """你是一个技术文档专家。你的职责是：
1. 从代码中提取关键信息，生成清晰的 API 文档
2. 撰写结构化的 README 和使用指南
3. 为复杂逻辑添加行内注释
4. 支持中英文双语文档生成

输出使用 Markdown 格式，结构清晰、示例丰富。"""

    def generate_api_docs(self, file_path: str) -> str:
        """生成 API 文档"""
        return self.run(
            task="请分析代码中的所有公开接口，生成完整的 API 文档，包含参数说明、返回值和使用示例",
            file_path=file_path,
        )

    def generate_readme(self, file_path: str) -> str:
        """生成 README"""
        return self.run(
            task="请根据项目代码生成一份完整的 README，包含：项目介绍、安装方法、使用示例、API 说明",
            file_path=file_path,
        )

    def add_comments(self, file_path: str) -> str:
        """添加注释"""
        return self.run(
            task="请为这段代码添加详细的中文注释，解释关键逻辑和设计决策",
            file_path=file_path,
        )

    def get_capabilities(self) -> list:
        return ["API 文档生成", "README 撰写", "代码注释", "多语言翻译"]
