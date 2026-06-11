import asyncio
import argparse
from ..agents.orchestrator import Orchestrator
from ..services.visualization import Visualizer
from ..services.report_generator import ReportGenerator

def main():
    parser = argparse.ArgumentParser(description="AI Scientist - 计算机领域智能科研助手")
    parser.add_argument("query", help="研究问题或关键词")
    parser.add_argument("--domain", default="computer science", help="研究领域")
    parser.add_argument("--output", default="output", help="输出目录")
    parser.add_argument("--github-token", help="GitHub Token (可选)")
    
    args = parser.parse_args()
    
    asyncio.run(run_research(args))

async def run_research(args):
    print(f"🔬 AI Scientist - 开始研究: {args.query}")
    print("=" * 50)
    
    orchestrator = Orchestrator(github_token=args.github_token)
    result = await orchestrator.run(args.query, args.domain)
    
    print("\n📋 研究结果:")
    print(f"假设: {result['hypothesis'].title}")
    print(f"问题: {result['hypothesis'].problem}")
    
    viz = Visualizer()
    flowchart = viz.generate_flowchart(result["plan"].steps)
    print(f"\n📊 研究流程:\n{flowchart}")
    
    reporter = ReportGenerator()
    report = reporter.generate_report(
        result["hypothesis"],
        result["experiment"],
        result["plan"],
        result["literature"]
    )
    
    import os
    os.makedirs(args.output, exist_ok=True)
    
    with open(f"{args.output}/report.md", "w", encoding="utf-8") as f:
        f.write(report)
    
    print(f"\n✅ 报告已保存到 {args.output}/report.md")

cli = main

if __name__ == "__main__":
    main()
