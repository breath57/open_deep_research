"""配置加载器 - 从 YAML 文件加载和管理配置."""

import os
from pathlib import Path
from typing import Any, Dict, Optional

import yaml
from pydantic import BaseModel, Field


class ProviderConfig(BaseModel):
    """LLM 提供商配置."""
    
    base_url: Optional[str] = None
    api_key_env: str
    models: Dict[str, str] = Field(default_factory=dict)


class ScenarioConfig(BaseModel):
    """场景配置."""
    
    provider: str
    model: str
    max_tokens: int = 8192
    temperature: float = 0.5
    description: Optional[str] = None

    @property
    def model_name_with_provider(self) -> str:
        """获取模型名称，包含提供商前缀."""
        from .config_loader import config_loader
        model_name = config_loader.get_config().providers[self.provider].models[self.model]
        return f"{self.provider}:{model_name}"


class AdvancedConfig(BaseModel):
    """高级配置."""
    
    max_structured_output_retries: int = 3
    allow_clarification: bool = True
    max_concurrent_research_units: int = 5
    max_researcher_iterations: int = 6
    max_react_tool_calls: int = 10
    max_content_length: int = 50000


class SearchConfig(BaseModel):
    """搜索 API 配置."""
    
    default_api: str = "tavily"
    tavily: Optional[Dict[str, Any]] = None


class YAMLConfig(BaseModel):
    """YAML 配置文件的完整结构."""
    
    providers: Dict[str, ProviderConfig]
    default_provider: str = "siliconflow"
    language: str = Field(default="zh")
    scenarios: Dict[str, ScenarioConfig]
    advanced: AdvancedConfig = Field(default_factory=AdvancedConfig)
    search: SearchConfig = Field(default_factory=SearchConfig)
    profiles: Optional[Dict[str, Dict[str, ScenarioConfig]]] = None


class ConfigLoader:
    """配置加载器，负责加载和解析 YAML 配置文件."""
    
    _instance: Optional['ConfigLoader'] = None
    _config: Optional[YAMLConfig] = None
    _active_profile: Optional[str] = None
    
    def __new__(cls):
        """单例模式."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def load_config(
        self, 
        config_path: Optional[str] = None,
        profile: Optional[str] = None
    ) -> YAMLConfig:
        """加载配置文件.
        
        Args:
            config_path: 配置文件路径（可选，默认为项目根目录的 config.yaml）
            profile: 使用的配置方案名称（可选）
            
        Returns:
            YAMLConfig: 加载的配置对象
            
        Raises:
            FileNotFoundError: 配置文件不存在
            ValueError: 配置文件格式错误
        """
        # 确定配置文件路径
        if config_path is None:
            # 从环境变量读取，或使用默认路径
            config_path = os.getenv("OPEN_DEEP_RESEARCH_CONFIG")
            if config_path is None:
                # 默认路径：项目根目录的 config.yaml
                # 当前文件: .../open_deep_research/src/open_deep_research/config_loader.py
                # 需要向上3层到达项目根目录: .../open_deep_research/
                current_file = Path(__file__).resolve()
                # parent: .../open_deep_research/src/open_deep_research/
                # parent.parent: .../open_deep_research/src/
                # parent.parent.parent: .../open_deep_research/
                project_root = current_file.parent.parent.parent
                config_path = project_root / "config.yaml"
        
        config_file = Path(config_path)
        if not config_file.exists():
            raise FileNotFoundError(f"配置文件不存在: {config_path}")
        
        # 加载 YAML 文件
        with open(config_file, 'r', encoding='utf-8') as f:
            config_data = yaml.safe_load(f)
        
        # 解析配置
        self._config = YAMLConfig(**config_data)
        
        # 如果指定了 profile，应用该配置方案
        if profile:
            self.activate_profile(profile)
        else:
            # 从环境变量读取 profile
            env_profile = os.getenv("OPEN_DEEP_RESEARCH_PROFILE")
            if env_profile:
                self.activate_profile(env_profile)
        
        return self._config
    
    def activate_profile(self, profile_name: str) -> None:
        """激活指定的配置方案.
        
        Args:
            profile_name: 配置方案名称（如 economy, performance, hybrid）
            
        Raises:
            ValueError: 配置方案不存在
        """
        if not self._config:
            raise RuntimeError("请先加载配置文件")
        
        if not self._config.profiles or profile_name not in self._config.profiles:
            raise ValueError(f"配置方案不存在: {profile_name}")
        
        # 应用配置方案
        profile = self._config.profiles[profile_name]
        for scenario_name, scenario_config in profile.items():
            if scenario_name in self._config.scenarios:
                self._config.scenarios[scenario_name] = scenario_config
        
        self._active_profile = profile_name
    
    def get_config(self) -> YAMLConfig:
        """获取当前配置.
        
        Returns:
            YAMLConfig: 当前配置对象
            
        Raises:
            RuntimeError: 配置尚未加载
        """
        if not self._config:
            # 尝试自动加载
            self.load_config()
        
        if not self._config:
            raise RuntimeError("配置尚未加载，请先调用 load_config()")
        
        return self._config
    
    def get_scenario_config(self, scenario: str) -> ScenarioConfig:
        """获取指定场景的配置.
        
        Args:
            scenario: 场景名称（如 summarization, research, compression, final_report）
            
        Returns:
            ScenarioConfig: 场景配置对象
            
        Raises:
            ValueError: 场景不存在
        """
        config = self.get_config()
        
        if scenario not in config.scenarios:
            raise ValueError(f"场景配置不存在: {scenario}")
        
        return config.scenarios[scenario]
    
    def get_model_name(self, provider: str, model_alias: str) -> str:
        """获取模型的完整名称.
        
        Args:
            provider: 提供商名称
            model_alias: 模型别名
            
        Returns:
            str: 模型完整名称
            
        Raises:
            ValueError: 提供商或模型不存在
        """
        config = self.get_config()
        
        if provider not in config.providers:
            raise ValueError(f"提供商不存在: {provider}")
        
        provider_config = config.providers[provider]
        
        # 如果是别名，返回完整名称；否则返回原值
        if model_alias in provider_config.models:
            return provider_config.models[model_alias]
        
        # 可能已经是完整名称了
        return model_alias
    
    def get_api_key(self, provider: str) -> Optional[str]:
        """获取指定提供商的 API Key.
        
        Args:
            provider: 提供商名称
            
        Returns:
            str: API Key，如果未设置则返回 None
        """
        config = self.get_config()
        
        if provider not in config.providers:
            return None
        
        provider_config = config.providers[provider]
        return os.getenv(provider_config.api_key_env)
    
    def get_base_url(self, provider: str) -> Optional[str]:
        """获取指定提供商的 base URL.
        
        Args:
            provider: 提供商名称
            
        Returns:
            str: base URL，如果未设置则返回 None
        """
        config = self.get_config()
        
        if provider not in config.providers:
            return None
        
        provider_config = config.providers[provider]
        return provider_config.base_url
    
    @property
    def active_profile(self) -> Optional[str]:
        """获取当前激活的配置方案名称."""
        return self._active_profile


# 全局配置加载器实例
config_loader = ConfigLoader()

