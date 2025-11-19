"""提示词加载器 - 根据语言配置动态加载提示词."""

import os
from typing import Any, Optional

from .locales import Language


class PromptLoader:
    """提示词加载器，负责根据语言配置加载对应的提示词."""
    
    _instance: Optional['PromptLoader'] = None
    _current_language: Language = Language.ENGLISH
    _prompts_module: Any = None
    
    def __new__(cls):
        """单例模式."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def set_language(self, language: Language) -> None:
        """设置当前语言并加载对应的提示词模块.
        
        Args:
            language: 要设置的语言
        """
        if self._current_language != language or self._prompts_module is None:
            self._current_language = language
            self._load_prompts_module()
    
    def _load_prompts_module(self) -> None:
        """加载当前语言的提示词模块."""
        if self._current_language == Language.CHINESE:
            from . import prompts_zh
            self._prompts_module = prompts_zh
        else:
            # 默认使用英文
            from . import prompts_en
            self._prompts_module = prompts_en
    
    def get_prompt(self, prompt_name: str) -> str:
        """获取指定名称的提示词.
        
        Args:
            prompt_name: 提示词名称
            
        Returns:
            str: 提示词内容
            
        Raises:
            AttributeError: 提示词不存在
        """
        if self._prompts_module is None:
            self._load_prompts_module()
        
        if not hasattr(self._prompts_module, prompt_name):
            raise AttributeError(f"提示词 '{prompt_name}' 不存在于语言 '{self._current_language.value}'")
        
        return getattr(self._prompts_module, prompt_name)
    
    def get_all_prompts(self) -> dict[str, str]:
        """获取所有提示词.
        
        Returns:
            dict: 提示词名称到内容的映射
        """
        if self._prompts_module is None:
            self._load_prompts_module()
        
        prompts = {}
        for attr_name in dir(self._prompts_module):
            if not attr_name.startswith('_'):
                attr_value = getattr(self._prompts_module, attr_name)
                if isinstance(attr_value, str):
                    prompts[attr_name] = attr_value
        
        return prompts
    
    @property
    def current_language(self) -> Language:
        """获取当前语言."""
        return self._current_language
    
    @classmethod
    def from_config(cls, language_code: Optional[str] = None) -> 'PromptLoader':
        """从配置创建提示词加载器.
        
        Args:
            language_code: 语言代码（可选，默认从环境变量或配置读取）
            
        Returns:
            PromptLoader: 提示词加载器实例
        """
        loader = cls()
        
        # 1. 优先使用传入的语言代码
        if language_code:
            language = Language.from_string(language_code)
        else:
            # 2. 从环境变量读取
            env_lang = os.getenv("OPEN_DEEP_RESEARCH_LANGUAGE")
            if env_lang:
                language = Language.from_string(env_lang)
            else:
                # 3. 从 config_loader 读取（如果有）
                try:
                    from ..config_loader import config_loader
                    config = config_loader.get_config()
                    if hasattr(config, 'language'):
                        language = Language.from_string(config.language)
                    else:
                        # 默认英文
                        language = Language.ENGLISH
                except Exception:
                    # 如果无法加载配置，使用默认英文
                    language = Language.ENGLISH
        
        loader.set_language(language)
        return loader


# 全局提示词加载器实例
prompt_loader = PromptLoader()


def get_prompts() -> dict[str, str]:
    """获取当前语言的所有提示词.
    
    这是一个便捷函数，用于快速获取所有提示词。
    
    Returns:
        dict: 提示词名称到内容的映射
    """
    return prompt_loader.get_all_prompts()


def initialize_prompts(language_code: Optional[str] = None) -> None:
    """初始化提示词加载器.
    
    Args:
        language_code: 语言代码（可选）
    """
    global prompt_loader
    prompt_loader = PromptLoader.from_config(language_code)

