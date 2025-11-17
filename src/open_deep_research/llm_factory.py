"""LLM 工厂类 - 统一管理不同提供商的模型初始化."""

import os
from typing import Any, Dict, Optional

from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel
from langchain_openai import ChatOpenAI


class LLMFactory:
    """LLM 工厂类，支持多个提供商的模型初始化.
    
    支持的提供商:
    - siliconflow: 硅基流动（国内可用）
    - openai: OpenAI
    - anthropic: Anthropic
    """
    
    @staticmethod
    def create_llm(
        provider: str,
        model: str,
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        **kwargs: Any
    ) -> BaseChatModel:
        """创建 LLM 实例.
        
        Args:
            provider: 提供商名称 (siliconflow, openai, anthropic)
            model: 模型名称
            max_tokens: 最大输出 token 数
            temperature: 温度参数
            api_key: API 密钥（可选，默认从环境变量读取）
            base_url: API 基础 URL（可选）
            **kwargs: 其他参数
            
        Returns:
            BaseChatModel: 初始化的模型实例
            
        Raises:
            ValueError: 不支持的提供商
        """
        if provider == "siliconflow":
            return LLMFactory._create_siliconflow_llm(
                model=model,
                max_tokens=max_tokens,
                temperature=temperature,
                api_key=api_key,
                base_url=base_url,
                **kwargs
            )
        elif provider == "openai":
            return LLMFactory._create_openai_llm(
                model=model,
                max_tokens=max_tokens,
                temperature=temperature,
                api_key=api_key,
                base_url=base_url,
                **kwargs
            )
        elif provider == "anthropic":
            return LLMFactory._create_anthropic_llm(
                model=model,
                max_tokens=max_tokens,
                temperature=temperature,
                api_key=api_key,
                **kwargs
            )
        else:
            raise ValueError(f"不支持的提供商: {provider}")
    
    @staticmethod
    def _create_siliconflow_llm(
        model: str,
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        **kwargs: Any
    ) -> ChatOpenAI:
        """创建硅基流动的 LLM 实例.
        
        硅基流动使用 OpenAI 兼容的 API，因此使用 ChatOpenAI 类。
        
        Args:
            model: 模型名称（如 deepseek-ai/DeepSeek-V3）
            max_tokens: 最大输出 token 数
            temperature: 温度参数
            api_key: API 密钥（可选）
            base_url: API 基础 URL（可选）
            **kwargs: 其他参数
            
        Returns:
            ChatOpenAI: 初始化的模型实例
        """
        # 从环境变量或参数获取配置
        api_key = api_key or os.getenv("SILICONFLOW_API_KEY")
        base_url = base_url or os.getenv("SILICONFLOW_API_BASE_URL", "https://api.siliconflow.cn/v1")
        
        if not api_key:
            raise ValueError("缺少 SILICONFLOW_API_KEY 环境变量或参数")
        
        # 构建参数字典
        params: Dict[str, Any] = {
            "model": model,
            "base_url": base_url,
            "api_key": api_key,
        }
        
        if max_tokens is not None:
            params["max_tokens"] = max_tokens
        if temperature is not None:
            params["temperature"] = temperature
            
        # 合并其他参数
        params.update(kwargs)
        
        return ChatOpenAI(**params)
    
    @staticmethod
    def _create_openai_llm(
        model: str,
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        **kwargs: Any
    ) -> BaseChatModel:
        """创建 OpenAI 的 LLM 实例.
        
        使用 langchain 的 init_chat_model 统一接口。
        
        Args:
            model: 模型名称
            max_tokens: 最大输出 token 数
            temperature: 温度参数
            api_key: API 密钥（可选）
            base_url: API 基础 URL（可选）
            **kwargs: 其他参数
            
        Returns:
            BaseChatModel: 初始化的模型实例
        """
        api_key = api_key or os.getenv("OPENAI_API_KEY")
        
        if not api_key:
            raise ValueError("缺少 OPENAI_API_KEY 环境变量或参数")
        
        params: Dict[str, Any] = {
            "model": model,
            "model_provider": "openai",
            "api_key": api_key,
        }
        
        if max_tokens is not None:
            params["max_tokens"] = max_tokens
        if temperature is not None:
            params["temperature"] = temperature
        if base_url is not None:
            params["base_url"] = base_url
            
        params.update(kwargs)
        
        return init_chat_model(**params)
    
    @staticmethod
    def _create_anthropic_llm(
        model: str,
        max_tokens: Optional[int] = None,
        temperature: Optional[float] = None,
        api_key: Optional[str] = None,
        **kwargs: Any
    ) -> BaseChatModel:
        """创建 Anthropic 的 LLM 实例.
        
        使用 langchain 的 init_chat_model 统一接口。
        
        Args:
            model: 模型名称
            max_tokens: 最大输出 token 数
            temperature: 温度参数
            api_key: API 密钥（可选）
            **kwargs: 其他参数
            
        Returns:
            BaseChatModel: 初始化的模型实例
        """
        api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        
        if not api_key:
            raise ValueError("缺少 ANTHROPIC_API_KEY 环境变量或参数")
        
        params: Dict[str, Any] = {
            "model": model,
            "model_provider": "anthropic",
            "api_key": api_key,
        }
        
        if max_tokens is not None:
            params["max_tokens"] = max_tokens
        if temperature is not None:
            params["temperature"] = temperature
            
        params.update(kwargs)
        
        return init_chat_model(**params)
    
    @staticmethod
    def from_config_string(
        model_string: str,
        max_tokens: Optional[int] = None,
        api_key: Optional[str] = None,
        **kwargs: Any
    ) -> BaseChatModel:
        """从配置字符串创建 LLM 实例.
        
        支持以下格式:
        - "provider:model" (如 "siliconflow:deepseek-ai/DeepSeek-V3")
        - "provider:model_alias" (如 "siliconflow:deepseek_v3")
        - "model" (使用默认提供商)
        
        Args:
            model_string: 模型配置字符串
            max_tokens: 最大输出 token 数
            api_key: API 密钥
            **kwargs: 其他参数
            
        Returns:
            BaseChatModel: 初始化的模型实例
        """
        if ":" in model_string:
            provider, model = model_string.split(":", 1)
        else:
            # 默认使用 siliconflow
            provider = "siliconflow"
            model = model_string
        
        return LLMFactory.create_llm(
            provider=provider,
            model=model,
            max_tokens=max_tokens,
            api_key=api_key,
            **kwargs
        )

