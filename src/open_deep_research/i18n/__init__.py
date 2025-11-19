"""国际化 (i18n) 模块 - 多语言提示词支持."""

from .locales import Language
from .prompt_loader import prompt_loader, get_prompts, initialize_prompts

__all__ = ["Language", "prompt_loader", "get_prompts", "initialize_prompts"]

