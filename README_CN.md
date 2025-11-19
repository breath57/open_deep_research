# 🔬 Open Deep Research - 中文使用指南

这是一个完全开源的深度研究代理，支持多个模型提供商、搜索工具和 MCP 服务器。**已针对国内用户优化，支持硅基流动等国内可用的 LLM 服务。**

## 🚀 快速开始（国内用户）

### 1. 克隆仓库并激活虚拟环境

```bash
git clone https://github.com/langchain-ai/open_deep_research.git
cd open_deep_research
uv venv
source .venv/bin/activate  # Windows 用户: .venv\Scripts\activate
```

### 2. 安装依赖

```bash
uv sync
# 或者
uv pip install -r pyproject.toml
```

### 3. 配置环境变量

```bash
cp .env.example .env
```

编辑 `.env` 文件，至少需要配置以下内容：

```bash
# 硅基流动 API（国内可用）
SILICONFLOW_API_KEY=你的硅基流动API密钥

# Tavily 搜索 API
TAVILY_API_KEY=你的Tavily API密钥
```

**获取 API 密钥：**
- **硅基流动**：访问 [https://siliconflow.cn](https://siliconflow.cn) 注册并获取 API 密钥
- **Tavily**：访问 [https://tavily.com](https://tavily.com) 注册并获取 API 密钥

### 4. 启动服务

```bash
uvx --refresh --from "langgraph-cli[inmem]" --with-editable . --python 3.11 langgraph dev --allow-blocking
```

服务启动后，你可以访问：
- 🚀 API: http://127.0.0.1:2024
- 🎨 Studio UI: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
- 📚 API Docs: http://127.0.0.1:2024/docs

## 🌐 多语言支持

Open Deep Research 现已支持多语言提示词！你可以选择使用**中文**或**英文**进行研究。

### 配置为中文

编辑 `config.yaml` 文件，添加或修改 `language` 配置：

```yaml
# 语言配置
language: "zh"  # 使用中文
```

或者在 `.env` 文件中设置环境变量：

```bash
OPEN_DEEP_RESEARCH_LANGUAGE=zh
```

### 配置为英文（默认）

```yaml
language: "en"  # 使用英文
```

配置语言后，所有的提示词和系统指令都会使用相应的语言，让研究代理能够更好地理解和处理你的中文请求。

**详细说明**：查看 [多语言支持文档](./MULTILINGUAL_README.md) 和 [I18N_GUIDE.md](./I18N_GUIDE.md)

## ⚙️ 配置说明

### 配置文件结构

项目使用 YAML 配置文件（`config.yaml`）来管理所有 LLM 相关的配置。配置文件分为以下几个部分：

#### 1. 提供商配置（providers）

定义不同的 LLM 提供商及其可用的模型：

```yaml
providers:
  siliconflow:  # 硅基流动（国内可用）
    base_url: "https://api.siliconflow.cn/v1"
    api_key_env: "SILICONFLOW_API_KEY"
    models:
      deepseek_v3: "deepseek-ai/DeepSeek-V3"
      qwen_max: "Qwen/Qwen2.5-72B-Instruct"
      # ... 更多模型
```

#### 2. 场景配置（scenarios）

为不同的使用场景配置合适的模型：

- **summarization**（总结）：用于总结搜索结果和网页内容
- **research**（研究）：用于主研究代理，负责规划和执行研究
- **compression**（压缩）：用于压缩研究发现
- **final_report**（最终报告）：用于撰写最终研究报告

示例配置：

```yaml
scenarios:
  summarization:
    provider: "siliconflow"
    model: "qwen_turbo"  # Qwen2.5-14B，速度快
    max_tokens: 8192
    temperature: 0.3
    
  research:
    provider: "siliconflow"
    model: "deepseek_v3"  # DeepSeek-V3，推理能力强
    max_tokens: 10000
    temperature: 0.5
```

#### 3. 配置方案（profiles）

预定义的配置组合，可以快速切换：

- **economy**（经济模式）：使用较小的模型，降低成本
- **performance**（高性能模式）：使用最强的模型，追求最佳效果
- **hybrid**（混合模式）：混合使用不同提供商的模型

切换配置方案：

```bash
# 在 .env 文件中设置
OPEN_DEEP_RESEARCH_PROFILE=economy
```

### 推荐配置

#### 国内用户推荐配置（默认）

默认配置已针对国内用户优化，使用硅基流动的模型：

- 总结：Qwen2.5-14B-Instruct（速度快，效果好）
- 研究：DeepSeek-V3（推理能力强）
- 压缩：Qwen2.5-32B-Instruct（平衡性能）
- 最终报告：DeepSeek-V3（写作质量高）

#### 经济模式（降低成本）

```bash
OPEN_DEEP_RESEARCH_PROFILE=economy
```

使用较小的模型，适合预算有限的用户。

#### 高性能模式（追求质量）

```bash
OPEN_DEEP_RESEARCH_PROFILE=performance
```

所有场景都使用最强的模型，追求最佳研究质量。

### 自定义配置

你可以直接编辑 `config.yaml` 文件来自定义配置：

1. **添加新的模型提供商**

```yaml
providers:
  my_provider:
    base_url: "https://api.example.com/v1"
    api_key_env: "MY_PROVIDER_API_KEY"
    models:
      my_model: "provider/model-name"
```

2. **修改场景配置**

```yaml
scenarios:
  research:
    provider: "my_provider"
    model: "my_model"
    max_tokens: 12000
    temperature: 0.6
```

3. **创建自己的配置方案**

```yaml
profiles:
  my_profile:
    summarization:
      provider: "siliconflow"
      model: "qwen_mini"
      max_tokens: 4096
    research:
      provider: "siliconflow"
      model: "deepseek_v3"
      max_tokens: 16000
    # ... 其他场景
```

## 🔍 支持的模型

### 硅基流动（SiliconFlow）

硅基流动是国内可用的 LLM 服务平台，提供多种开源模型：

#### DeepSeek 系列
- **DeepSeek-V3**：最新最强的推理模型，适合复杂研究任务
- **DeepSeek-V2.5**：平衡性能和成本
- **DeepSeek-Coder-V2-Instruct**：专注代码相关任务

#### Qwen 系列
- **Qwen2.5-72B-Instruct**：大参数量，能力强
- **Qwen2.5-32B-Instruct**：平衡选择
- **Qwen2.5-14B-Instruct**：速度快，适合总结任务
- **Qwen2.5-7B-Instruct**：最经济的选择

#### 其他模型
- **GLM-4-9B-Chat**：清华大学的模型
- **Yi-1.5-34B-Chat**：零一万物的模型

### OpenAI（需要国际网络）

- GPT-4.1
- GPT-4.1-mini
- GPT-5

### Anthropic（需要国际网络）

- Claude Sonnet 4
- Claude Opus 4

## 🎯 使用建议

### 场景选择

1. **日常研究任务**
   - 使用默认配置即可
   - 成本适中，质量良好

2. **预算有限**
   - 使用 `economy` 配置方案
   - 或手动选择较小的模型（如 Qwen2.5-7B）

3. **重要研究任务**
   - 使用 `performance` 配置方案
   - 所有场景都使用最强模型

4. **有国际网络**
   - 可以尝试 `hybrid` 配置方案
   - 混合使用不同提供商的优势

### 模型选择原则

- **总结场景**：选择速度快的模型（如 Qwen2.5-14B）
- **研究场景**：选择推理能力强的模型（如 DeepSeek-V3）
- **压缩场景**：选择平衡性能的模型（如 Qwen2.5-32B）
- **最终报告**：选择写作能力强的模型（如 DeepSeek-V3）

## 🛠️ 高级配置

### 配置优先级

配置的优先级从高到低：

1. **RunnableConfig**（运行时配置）
2. **环境变量**
3. **YAML 配置文件**

这意味着你可以通过环境变量覆盖 YAML 配置。

### 环境变量配置

除了 YAML 配置，你还可以通过环境变量进行配置：

```bash
# 指定配置文件路径
OPEN_DEEP_RESEARCH_CONFIG=/path/to/config.yaml

# 选择配置方案
OPEN_DEEP_RESEARCH_PROFILE=economy

# 直接覆盖模型配置
RESEARCH_MODEL=siliconflow:deepseek-ai/DeepSeek-V3
```

### 其他高级设置

在 `config.yaml` 的 `advanced` 部分：

```yaml
advanced:
  max_structured_output_retries: 3  # 结构化输出重试次数
  allow_clarification: true  # 是否允许向用户澄清
  max_concurrent_research_units: 5  # 最大并发研究单元
  max_researcher_iterations: 6  # 最大研究迭代次数
  max_react_tool_calls: 10  # 最大工具调用次数
  max_content_length: 50000  # 网页内容最大长度
```

## 📊 性能对比

根据我们的测试，不同配置的性能对比（仅供参考）：

| 配置方案 | 研究质量 | 速度 | 成本（每次研究）|
|---------|---------|-----|----------------|
| economy | ⭐⭐⭐ | ⚡⚡⚡ | ¥0.5-2 |
| default | ⭐⭐⭐⭐ | ⚡⚡ | ¥2-5 |
| performance | ⭐⭐⭐⭐⭐ | ⚡ | ¥5-10 |

注：成本取决于研究的复杂度和深度。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

如果你发现了更好的模型配置组合，或者想添加新的提供商支持，请随时贡献。

## 📄 许可证

MIT License

## 🔗 相关链接

- [原始 README（英文）](README.md)
- [硅基流动官网](https://siliconflow.cn)
- [DeepSeek 官网](https://www.deepseek.com)
- [通义千问官网](https://tongyi.aliyun.com)
- [Tavily 搜索 API](https://tavily.com)

