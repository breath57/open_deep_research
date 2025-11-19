"""多语言功能使用示例."""

import os
import sys

# 添加项目路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from open_deep_research import prompts
from open_deep_research.i18n import initialize_prompts


def example_1_basic_usage():
    """示例 1: 基本使用 - 切换语言"""
    print("=" * 80)
    print("示例 1: 基本使用 - 切换语言")
    print("=" * 80)
    
    # 使用英文
    print("\n--- 使用英文提示词 ---")
    prompts.set_language("en")
    print(f"当前语言: {prompts.get_current_language()}")
    prompt = prompts.clarify_with_user_instructions
    print(f"提示词开头: {prompt[:100]}...\n")
    
    # 切换到中文
    print("--- 切换到中文提示词 ---")
    prompts.set_language("zh")
    print(f"当前语言: {prompts.get_current_language()}")
    prompt = prompts.clarify_with_user_instructions
    print(f"提示词开头: {prompt[:100]}...\n")


def example_2_environment_variable():
    """示例 2: 使用环境变量配置"""
    print("=" * 80)
    print("示例 2: 使用环境变量配置")
    print("=" * 80)
    
    # 保存原始环境变量
    original = os.environ.get("OPEN_DEEP_RESEARCH_LANGUAGE")
    
    # 设置环境变量为中文
    print("\n--- 通过环境变量设置中文 ---")
    os.environ["OPEN_DEEP_RESEARCH_LANGUAGE"] = "zh"
    initialize_prompts()  # 重新初始化以读取环境变量
    print(f"当前语言: {prompts.get_current_language()}")
    prompt = prompts.lead_researcher_prompt
    print(f"提示词开头: {prompt[:100]}...\n")
    
    # 恢复环境变量
    if original:
        os.environ["OPEN_DEEP_RESEARCH_LANGUAGE"] = original
    else:
        os.environ.pop("OPEN_DEEP_RESEARCH_LANGUAGE", None)


def example_3_all_prompts():
    """示例 3: 获取所有提示词"""
    print("=" * 80)
    print("示例 3: 获取所有提示词")
    print("=" * 80)
    
    # 获取所有英文提示词
    print("\n--- 英文提示词列表 ---")
    prompts.set_language("en")
    from open_deep_research.i18n import get_prompts
    all_prompts = get_prompts()
    for name in sorted(all_prompts.keys()):
        print(f"  - {name}")
    
    # 获取所有中文提示词
    print("\n--- 中文提示词列表 ---")
    prompts.set_language("zh")
    all_prompts = get_prompts()
    for name in sorted(all_prompts.keys()):
        print(f"  - {name}")


def example_4_prompt_formatting():
    """示例 4: 使用提示词模板"""
    print("=" * 80)
    print("示例 4: 使用提示词模板")
    print("=" * 80)
    
    from datetime import datetime
    
    # 英文版本
    print("\n--- 英文版本 ---")
    prompts.set_language("en")
    template = prompts.clarify_with_user_instructions
    formatted = template.format(
        messages="User: I want to research AI safety",
        date=datetime.now().strftime("%Y-%m-%d")
    )
    print(f"格式化后的提示词开头:\n{formatted[:200]}...\n")
    
    # 中文版本
    print("--- 中文版本 ---")
    prompts.set_language("zh")
    template = prompts.clarify_with_user_instructions
    formatted = template.format(
        messages="用户：我想研究 AI 安全",
        date=datetime.now().strftime("%Y-%m-%d")
    )
    print(f"格式化后的提示词开头:\n{formatted[:200]}...\n")


def example_5_language_variants():
    """示例 5: 语言代码变体"""
    print("=" * 80)
    print("示例 5: 语言代码变体")
    print("=" * 80)
    
    variants = [
        ("en", "English"),
        ("en-US", "English (US)"),
        ("en-GB", "English (UK)"),
        ("zh", "Chinese"),
        ("zh-CN", "Chinese (Simplified)"),
        ("zh-TW", "Chinese (Traditional)"),
    ]
    
    print("\n所有这些语言代码都能正确识别：\n")
    for code, name in variants:
        prompts.set_language(code)
        actual_lang = prompts.get_current_language()
        print(f"  {code:8} ({name:25}) -> 实际语言: {actual_lang}")


def main():
    """运行所有示例"""
    print("\n" + "🌐" * 40)
    print("Open Deep Research - 多语言功能示例")
    print("🌐" * 40 + "\n")
    
    try:
        example_1_basic_usage()
        input("\n按 Enter 继续下一个示例...")
        
        example_2_environment_variable()
        input("\n按 Enter 继续下一个示例...")
        
        example_3_all_prompts()
        input("\n按 Enter 继续下一个示例...")
        
        example_4_prompt_formatting()
        input("\n按 Enter 继续下一个示例...")
        
        example_5_language_variants()
        
        print("\n" + "=" * 80)
        print("✅ 所有示例运行完成！")
        print("=" * 80 + "\n")
        
    except KeyboardInterrupt:
        print("\n\n用户中断，退出示例。\n")
    except Exception as e:
        print(f"\n❌ 示例运行出错: {e}\n")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

