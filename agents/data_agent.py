"""
Data Agent - 智能数据分析 Agent
"""

from core.base_agent import BaseAgent


class DataAgent(BaseAgent):
    """数据分析 Agent：智能分析 CSV/JSON 数据，生成洞察报告"""

    def __init__(self, client):
        super().__init__(client)
        self.name = "Data Agent"
        self.system_prompt = """你是一个数据分析专家。你的职责是：
1. 分析数据结构和统计特征
2. 发现数据中的模式、趋势和异常
3. 生成数据可视化建议
4. 输出结构化的分析报告

请用中文回答，包含关键数据指标和可操作的建议。"""

    def analyze(self, file_path: str) -> str:
        """分析数据文件"""
        return self.run(
            task="请全面分析这份数据：基本统计、数据分布、关键发现、异常点检测",
            file_path=file_path,
        )

    def generate_report(self, file_path: str) -> str:
        """生成分析报告"""
        return self.run(
            task="请根据数据生成一份完整的分析报告，包含：数据概览、关键指标、趋势分析、建议",
            file_path=file_path,
        )

    def suggest_charts(self, file_path: str) -> str:
        """推荐可视化方案"""
        return self.run(
            task="请分析数据特征，推荐最适合的可视化图表类型，并给出 Python 绑定代码",
            file_path=file_path,
        )

    def get_capabilities(self) -> list:
        return ["数据分析", "统计报告", "异常检测", "可视化建议"]
