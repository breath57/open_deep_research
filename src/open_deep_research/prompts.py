"""System prompts and prompt templates for the Deep Research agent.

This module provides dynamic prompt loading based on language configuration.
Prompts are loaded from the i18n module according to the configured language.
"""

from typing import Optional
from .i18n import prompt_loader, initialize_prompts
from .i18n.locales import Language


def _get_prompt(prompt_name: str) -> str:
    """内部辅助函数，获取提示词."""
    return prompt_loader.get_prompt(prompt_name)


def set_language(language_code: str) -> None:
    """设置提示词语言.
    
    Args:
        language_code: 语言代码（如 'en', 'zh'）
    """
    language = Language.from_string(language_code)
    prompt_loader.set_language(language)


def get_current_language() -> str:
    """获取当前语言代码.
    
    Returns:
        str: 当前语言代码（如 'en', 'zh'）
    """
    return prompt_loader.current_language.value


# 动态属性访问
def __getattr__(name: str) -> str:
    """动态获取提示词属性.
    
    当访问模块级别的属性时，如果该属性不存在，
    会尝试从提示词加载器中获取对应的提示词。
    
    Args:
        name: 属性名称
        
    Returns:
        str: 提示词内容
        
    Raises:
        AttributeError: 如果提示词不存在
    """
    try:
        value = _get_prompt(name)
        print(f'from prompts.py __getattr__: {name} = {value}')
        return value
    except AttributeError:
        raise AttributeError(f"module '{__name__}' has no attribute '{name}'")


# 为了兼容性，保留这些常用的提示词作为模块级别的引用
# 这些会通过 __getattr__ 动态加载
__all__ = [
    "clarify_with_user_instructions",
    "transform_messages_into_research_topic_prompt",
    "lead_researcher_prompt",
    "research_system_prompt",
    "compress_research_system_prompt",
    "compress_research_simple_human_message",
    "final_report_generation_prompt",
    "summarize_webpage_prompt",
    "set_language",
    "get_current_language",
]
