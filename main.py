"""
MIMO Agent Hub - 基于小米 MiMo 的 AI Agent 工作流平台
"""

import argparse
import sys
from agents.code_agent import CodeAgent
from agents.doc_agent import DocAgent
from agents.data_agent import DataAgent
from agents.chat_agent import ChatAgent
from core.orchestrator import Orchestrator
from core.mimo_client import MimoClient
from rich.console import Console
from rich.panel import Panel

console = Console()

BANNER = """
🤖 MIMO Agent Hub v1.0
基于小米 MiMo 大模型的 AI Agent 工作流平台
"""

def main():
    parser = argparse.ArgumentParser(description="MIMO Agent Hub")
    parser.add_argument("--task", type=str, help="任务描述")
    parser.add_argument("--agent", type=str, choices=["code", "doc", "data", "chat"],
                        default="chat", help="选择 Agent (默认: chat)")
    parser.add_argument("--file", type=str, help="输入文件路径")
    parser.add_argument("--output", type=str, help="输出文件路径")
    parser.add_argument("--model", type=str, default="mimo-v2-pro", help="MiMo 模型版本")
    parser.add_argument("--interactive", action="store_true", help="交互模式")

    args = parser.parse_args()

    console.print(Panel(BANNER, style="bold cyan"))

    # 初始化 MiMo 客户端
    client = MimoClient(model=args.model)

    # Agent 映射
    agents = {
        "code": CodeAgent(client),
        "doc": DocAgent(client),
        "data": DataAgent(client),
        "chat": ChatAgent(client),
    }

    agent = agents[args.agent]

    if args.interactive:
        run_interactive(agent)
    elif args.task:
        result = agent.run(task=args.task, file_path=args.file, output=args.output)
        console.print(result)
    else:
        console.print("[red]请指定 --task 或 --interactive[/red]")
        sys.exit(1)


def run_interactive(agent):
    """交互模式"""
    console.print(f"[green]已启动 {agent.name}，输入 'quit' 退出[/green]\n")
    while True:
        try:
            user_input = console.input("[bold blue]>>> [/bold blue]")
            if user_input.strip().lower() in ("quit", "exit", "q"):
                console.print("[yellow]再见！[/yellow]")
                break
            result = agent.run(task=user_input)
            console.print(Panel(result, title=agent.name, border_style="green"))
        except KeyboardInterrupt:
            console.print("\n[yellow]再见！[/yellow]")
            break


if __name__ == "__main__":
    main()
