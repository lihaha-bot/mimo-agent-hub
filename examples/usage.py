"""
示例：使用 MIMO Agent Hub 进行代码审查
"""

from agents import CodeAgent
from core import MimoClient


def main():
    # 初始化客户端
    client = MimoClient(model="mimo-v2-pro")

    # 创建代码审查 Agent
    agent = CodeAgent(client)

    # 审查当前文件
    result = agent.review("examples/sample_code.py")
    print("=== 代码审查报告 ===")
    print(result)


if __name__ == "__main__":
    main()
