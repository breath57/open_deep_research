"""Configuration management for the Open Deep Research system."""

import os
from enum import Enum
from typing import Any, List, Optional

from langchain_core.runnables import RunnableConfig
from pydantic import BaseModel, Field

from open_deep_research.config_loader import config_loader, ScenarioConfig


class SearchAPI(Enum):
    """Enumeration of available search API providers."""
    
    ANTHROPIC = "anthropic"
    OPENAI = "openai"
    TAVILY = "tavily"
    NONE = "none"

class MCPConfig(BaseModel):
    """Configuration for Model Context Protocol (MCP) servers."""
    
    url: Optional[str] = Field(
        default=None,
        optional=True,
    )
    """The URL of the MCP server"""
    tools: Optional[List[str]] = Field(
        default=None,
        optional=True,
    )
    """The tools to make available to the LLM"""
    auth_required: Optional[bool] = Field(
        default=False,
        optional=True,
    )
    """Whether the MCP server requires authentication"""

class Configuration(BaseModel):
    """Main configuration class for the Deep Research agent."""
    
    # General Configuration
    language: str = Field(
        default="zh",
        metadata={
            "x_oap_ui_config": {
                "type": "select",
                "default": "zh",
                "description": "Language for prompts and interactions",
                "options": [
                    {"label": "中文", "value": "zh"},
                    {"label": "English", "value": "en"}
                ]
            }
        }
    )
    max_structured_output_retries: int = Field(
        default=5,
        metadata={
            "x_oap_ui_config": {
                "type": "number",
                "default": 5,
                "min": 1,
                "max": 10,
                "description": "Maximum number of retries for structured output calls from models"
            }
        }
    )
    allow_clarification: bool = Field(
        default=True,
        metadata={
            "x_oap_ui_config": {
                "type": "boolean",
                "default": True,
                "description": "Whether to allow the researcher to ask the user clarifying questions before starting research"
            }
        }
    )
    max_concurrent_research_units: int = Field(
        default=5,
        metadata={
            "x_oap_ui_config": {
                "type": "slider",
                "default": 5,
                "min": 1,
                "max": 20,
                "step": 1,
                "description": "Maximum number of research units to run concurrently. This will allow the researcher to use multiple sub-agents to conduct research. Note: with more concurrency, you may run into rate limits."
            }
        }
    )
    # Research Configuration
    search_api: SearchAPI = Field(
        default=SearchAPI.TAVILY,
        metadata={
            "x_oap_ui_config": {
                "type": "select",
                "default": "tavily",
                "description": "Search API to use for research. NOTE: Make sure your Researcher Model supports the selected search API.",
                "options": [
                    {"label": "Tavily", "value": SearchAPI.TAVILY.value},
                    {"label": "OpenAI Native Web Search", "value": SearchAPI.OPENAI.value},
                    {"label": "Anthropic Native Web Search", "value": SearchAPI.ANTHROPIC.value},
                    {"label": "None", "value": SearchAPI.NONE.value}
                ]
            }
        }
    )
    max_researcher_iterations: int = Field(
        default=6,
        metadata={
            "x_oap_ui_config": {
                "type": "slider",
                "default": 6,
                "min": 1,
                "max": 10,
                "step": 1,
                "description": "Maximum number of research iterations for the Research Supervisor. This is the number of times the Research Supervisor will reflect on the research and ask follow-up questions."
            }
        }
    )
    max_react_tool_calls: int = Field(
        default=10,
        metadata={
            "x_oap_ui_config": {
                "type": "slider",
                "default": 10,
                "min": 1,
                "max": 30,
                "step": 1,
                "description": "Maximum number of tool calling iterations to make in a single researcher step."
            }
        }
    )
    # Model Configuration
    summarization_model: str = Field(
        default=config_loader.get_scenario_config("summarization").model_name_with_provider,
        metadata={
            "x_oap_ui_config": {
                "type": "text",
                "default": config_loader.get_scenario_config("summarization").model_name_with_provider,
                "description": "Model for summarizing research results from Tavily search results"
            }
        }
    )
    summarization_model_max_tokens: int = Field(
        default=config_loader.get_scenario_config("summarization").max_tokens,
        metadata={
            "x_oap_ui_config": {
                "type": "number",
                "default": config_loader.get_scenario_config("summarization").max_tokens,
                "description": "Maximum output tokens for summarization model"
            }
        }
    )
    max_content_length: int = Field(
        default=50000,
        metadata={
            "x_oap_ui_config": {
                "type": "number",
                "default": 50000,
                "min": 1000,
                "max": 200000,
                "description": "Maximum character length for webpage content before summarization"
            }
        }
    )
    research_model: str = Field(
        default=config_loader.get_scenario_config("research").model_name_with_provider,
        metadata={
            "x_oap_ui_config": {
                "type": "text",
                "default": config_loader.get_scenario_config("research").model_name_with_provider,
                "description": "Model for conducting research. NOTE: Make sure your Researcher Model supports the selected search API."
            }
        }
    )
    research_model_max_tokens: int = Field(
        default=config_loader.get_scenario_config("research").max_tokens,
        metadata={
            "x_oap_ui_config": {
                "type": "number",
                "default": config_loader.get_scenario_config("research").max_tokens,
                "description": "Maximum output tokens for research model"
            }
        }
    )
    compression_model: str = Field(
        default=config_loader.get_scenario_config("compression").model_name_with_provider,
        metadata={
            "x_oap_ui_config": {
                "type": "text",
                "default": config_loader.get_scenario_config("compression").model_name_with_provider,
                "description": "Model for compressing research findings from sub-agents. NOTE: Make sure your Compression Model supports the selected search API."
            }
        }
    )
    compression_model_max_tokens: int = Field(
        default=config_loader.get_scenario_config("compression").max_tokens,
        metadata={
            "x_oap_ui_config": {
                "type": "number",
                "default": config_loader.get_scenario_config("compression").max_tokens,
                "description": "Maximum output tokens for compression model"
            }
        }
    )
    final_report_model: str = Field(
        default=config_loader.get_scenario_config("final_report").model_name_with_provider,
        metadata={
            "x_oap_ui_config": {
                "type": "text",
                "default": config_loader.get_scenario_config("final_report").model_name_with_provider,
                "description": "Model for writing the final report from all research findings"
            }
        }
    )
    final_report_model_max_tokens: int = Field(
        default=config_loader.get_scenario_config("final_report").max_tokens,
        metadata={
            "x_oap_ui_config": {
                "type": "number",
                "default": config_loader.get_scenario_config("final_report").max_tokens,
                "description": "Maximum output tokens for final report model"
            }
        }
    )
    # MCP server configuration
    mcp_config: Optional[MCPConfig] = Field(
        default=None,
        optional=True,
        metadata={
            "x_oap_ui_config": {
                "type": "mcp",
                "description": "MCP server configuration"
            }
        }
    )
    mcp_prompt: Optional[str] = Field(
        default=None,
        optional=True,
        metadata={
            "x_oap_ui_config": {
                "type": "text",
                "description": "Any additional instructions to pass along to the Agent regarding the MCP tools that are available to it."
            }
        }
    )


    @classmethod
    def from_runnable_config(
        cls, config: Optional[RunnableConfig] = None
    ) -> "Configuration":
        """Create a Configuration instance from a RunnableConfig.
        
        优先级：RunnableConfig > 环境变量 > YAML 配置文件
        """
        configurable = config.get("configurable", {}) if config else {}
        
        # 尝试加载 YAML 配置
        yaml_config = None
        try:
            yaml_config = config_loader.get_config()
        except Exception:
            # 如果没有 YAML 配置，使用默认值
            pass
        
        field_names = list(cls.model_fields.keys())
        values: dict[str, Any] = {}
        
        for field_name in field_names:
            # 1. 优先从 RunnableConfig 读取
            value = configurable.get(field_name)
            
            # 2. 其次从环境变量读取
            if value is None:
                value = os.environ.get(field_name.upper())
            
            # 3. 最后从 YAML 配置文件读取
            if value is None and yaml_config:
                value = cls._get_value_from_yaml(field_name, yaml_config)
            
            if value is not None:
                values[field_name] = value
        
        return cls(**{k: v for k, v in values.items() if v is not None})
    
    @classmethod
    def _get_value_from_yaml(cls, field_name: str, yaml_config) -> Any:
        """从 YAML 配置中获取字段值."""
        # 模型相关配置
        if field_name == "summarization_model":
            scenario = yaml_config.scenarios.get("summarization")
            if scenario:
                return cls._build_model_string(scenario, yaml_config)
        elif field_name == "summarization_model_max_tokens":
            scenario = yaml_config.scenarios.get("summarization")
            return scenario.max_tokens if scenario else None
        elif field_name == "research_model":
            scenario = yaml_config.scenarios.get("research")
            if scenario:
                return cls._build_model_string(scenario, yaml_config)
        elif field_name == "research_model_max_tokens":
            scenario = yaml_config.scenarios.get("research")
            return scenario.max_tokens if scenario else None
        elif field_name == "compression_model":
            scenario = yaml_config.scenarios.get("compression")
            if scenario:
                return cls._build_model_string(scenario, yaml_config)
        elif field_name == "compression_model_max_tokens":
            scenario = yaml_config.scenarios.get("compression")
            return scenario.max_tokens if scenario else None
        elif field_name == "final_report_model":
            scenario = yaml_config.scenarios.get("final_report")
            if scenario:
                return cls._build_model_string(scenario, yaml_config)
        elif field_name == "final_report_model_max_tokens":
            scenario = yaml_config.scenarios.get("final_report")
            return scenario.max_tokens if scenario else None
        # 高级配置
        elif field_name in ["max_structured_output_retries", "allow_clarification", 
                           "max_concurrent_research_units", "max_researcher_iterations",
                           "max_react_tool_calls", "max_content_length"]:
            return getattr(yaml_config.advanced, field_name, None)
        # 搜索配置
        elif field_name == "search_api":
            api_name = yaml_config.search.default_api
            return SearchAPI(api_name) if api_name else None
        # 语言配置
        elif field_name == "language":
            return getattr(yaml_config, "language", None)
        
        return None
    
    @staticmethod
    def _build_model_string(scenario: ScenarioConfig, yaml_config) -> str:
        """构建模型字符串（格式：provider:model）."""
        provider = scenario.provider
        model_alias = scenario.model
        
        # 获取模型完整名称
        if provider in yaml_config.providers:
            provider_config = yaml_config.providers[provider]
            if model_alias in provider_config.models:
                model_name = provider_config.models[model_alias]
            else:
                model_name = model_alias
        else:
            model_name = model_alias
        
        return f"{provider}:{model_name}"

    class Config:
        """Pydantic configuration."""
        
        arbitrary_types_allowed = True