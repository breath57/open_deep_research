"""使用硅基流动进行深度研究的示例.

这个示例展示了如何使用重构后的配置系统，通过硅基流动的 API 进行研究。
"""

import asyncio
import os
import sys
from pathlib import Path

# 加载环境变量配置
from dotenv import load_dotenv
load_dotenv()
assert os.getenv("SILICONFLOW_API_KEY"), "SILICONFLOW_API_KEY is not set"
assert os.getenv("TAVILY_API_KEY"), "TAVILY_API_KEY is not set"


# 添加项目路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / "src"))

from langchain_core.messages import HumanMessage
from open_deep_research.deep_researcher import deep_researcher
from open_deep_research.config_loader import config_loader
from open_deep_research.configuration import Configuration

# 加载配置
try:
    yaml_config = config_loader.load_config()
    print(f"✅ 成功加载配置文件")
    print(f"   默认提供商: {yaml_config.default_provider}")
    
    # 显示当前配置
    config = Configuration.from_runnable_config(None)
    print(f"\n当前模型配置:")
    print(f"   总结模型: {config.summarization_model}")
    print(f"   研究模型: {config.research_model}")
    print(f"   压缩模型: {config.compression_model}")
    print(f"   报告模型: {config.final_report_model}")
    print()
except Exception as e:
    print(f"⚠️  配置加载失败: {e}")
    import traceback
    traceback.print_exc()
    print("\n将使用默认配置（可能不工作）\n")


async def run_research(question: str):
    """运行研究查询.
    
    Args:
        question: 研究问题
    """
    print(f"研究问题: {question}")
    print("=" * 50)
    
    # 准备输入
    inputs = {
        "messages": [HumanMessage(content=question)]
    }
    
    # 运行研究
    print("\n开始研究...\n")
    
    async for event in deep_researcher.astream(inputs, stream_mode="values"):
        # 获取最新消息
        messages = event.get("messages", [])
        if messages:
            last_message = messages[-1]
            
            # 打印进度
            if hasattr(last_message, "content"):
                content = last_message.content
                if content and len(content) > 0:
                    print(f"\n{'=' * 50}")
                    print(content[:200])
                    if len(content) > 200:
                        print("...")
        
        # 打印当前状态
        if "research_brief" in event:
            print(f"\n📋 研究简报: {event['research_brief'][:100]}...")
        
        if "notes" in event and event["notes"]:
            print(f"\n📝 研究笔记数量: {len(event['notes'])}")
        
        if "final_report" in event:
            print("\n" + "=" * 50)
            print("✅ 研究完成！")
            print("=" * 50)
            print("\n最终报告:")
            print(event["final_report"])


def main():
    """主函数."""
    # 检查环境变量
    if not os.getenv("SILICONFLOW_API_KEY"):
        print("❌ 错误: 未设置 SILICONFLOW_API_KEY 环境变量")
        print("请在 .env 文件中设置你的硅基流动 API 密钥")
        return 1
    
    if not os.getenv("TAVILY_API_KEY"):
        print("⚠️  警告: 未设置 TAVILY_API_KEY 环境变量")
        print("搜索功能可能无法正常工作")
    
    # 示例研究问题
    questions = [
        "人工智能在医疗领域有哪些最新应用？",
        "量子计算的最新进展是什么？",
        "碳中和技术有哪些创新方案？",
    ]
    
    print("=" * 50)
    print("Open Deep Research - 硅基流动示例")
    print("=" * 50)
    print("\n可用的研究问题:")
    for i, q in enumerate(questions, 1):
        print(f"{i}. {q}")
    
    # 让用户选择或输入问题
    print("\n请选择一个问题编号，或输入你自己的问题:")
    user_input = input("> ").strip()
    
    if user_input.isdigit():
        idx = int(user_input) - 1
        if 0 <= idx < len(questions):
            question = questions[idx]
        else:
            print("❌ 无效的问题编号")
            return 1
    else:
        question = user_input
    
    if not question:
        print("❌ 问题不能为空")
        return 1
    
    # 运行研究
    try:
        asyncio.run(run_research(question))
        return 0
    except KeyboardInterrupt:
        print("\n\n⚠️  研究被用户中断")
        return 1
    except Exception as e:
        print(f"\n\n❌ 研究过程中出错: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())

