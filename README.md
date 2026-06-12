# AI Scientist

基于 MiMo 大模型的计算机领域智能科研助手

## 简介

AI Scientist 是一个利用大语言模型自动生成科学假设的研究系统。它能够：

- 自动搜索和分析学术论文（ArXiv）和代码仓库（GitHub）
- 基于文献生成创新性的科学假设
- 设计完整的实验方案
- 生成结构化的研究报告

## 功能特性

| 功能 | 说明 |
|------|------|
| 文献挖掘 | 从 ArXiv 和 GitHub 搜索相关文献 |
| 假设生成 | 基于文献自动生成可验证的科学假设 |
| 实验设计 | 设计完整的实验方案，包含数据集、基线方法、评估指标 |
| 可视化 | 生成研究流程图（Mermaid）和数据图表（Plotly） |
| 报告生成 | 输出结构化的 Markdown 研究报告 |

## 技术栈

- **后端**: Python 3.10+, FastAPI, Pydantic
- **AI 模型**: mimo-v2.5-pro (小米开放平台)
- **数据源**: ArXiv API, GitHub API
- **可视化**: Mermaid, Plotly

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 API 密钥

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入你的 MiMo API 密钥：

```
MIMO_API_KEY=your_api_key_here
MIMO_API_BASE_URL=https://api.xiaomimimo.com/v1
```

### 3. 运行

**CLI 模式：**

```bash
python -m ai_scientist cli "transformer attention mechanism"
```

**API 服务器模式：**

```bash
python -m ai_scientist server
```

访问 http://localhost:8000/docs 查看 API 文档

## 项目结构

```
├── src/ai_scientist/
│   ├── agents/              # 智能体模块
│   │   ├── literature_agent.py   # 文献挖掘
│   │   ├── hypothesis_agent.py   # 假设生成
│   │   ├── experiment_agent.py   # 实验设计
│   │   └── orchestrator.py       # 协调器
│   ├── api/                 # FastAPI 后端
│   │   ├── main.py
│   │   └── routes.py
│   ├── cli/                 # 命令行界面
│   ├── models/              # 数据模型
│   │   └── schemas.py
│   ├── services/            # 服务模块
│   │   ├── mimo_client.py        # MiMo API 客户端
│   │   ├── visualization.py      # 可视化服务
│   │   └── report_generator.py   # 报告生成器
│   └── main.py              # 主入口
├── tests/                   # 测试文件
├── docs/                    # 文档
├── frontend/                # Web 前端（React）
├── requirements.txt
├── pyproject.toml
└── README.md
```

## API 接口

### POST /api/research

发起研究请求

**请求体：**

```json
{
  "query": "transformer attention mechanism optimization",
  "domain": "computer science",
  "github_token": "optional_github_token"
}
```

**响应：**

```json
{
  "hypothesis": {
    "title": "假设标题",
    "problem": "问题描述",
    "rationale": "理论依据",
    "methods": ["方法1", "方法2"]
  },
  "experiment": {
    "name": "实验名称",
    "dataset": "数据集",
    "baselines": ["基线方法"],
    "metrics": ["评估指标"]
  },
  "plan": {
    "steps": ["步骤1", "步骤2"]
  },
  "report": "完整的 Markdown 报告",
  "flowchart": "Mermaid 流程图"
}
```

## 示例输出

### 研究流程图

```mermaid
graph TD
    A[Literature Review: Found 10 papers] --> B[Hypothesis Generation]
    B --> C[Experiment Design]
    C --> D[Analysis and Validation]
```

### 研究报告

```markdown
# 自适应上下文感知注意力机制（ACAM）

## Problem Statement
现有基于Transformer的时序推荐模型难以根据用户行为序列的动态上下文...

## Methods
- 自适应注意力权重调整
- 多尺度时间特征提取

## Experiment Design
- Dataset: Amazon Electronics, MovieLens-1M
- Baselines: Déjà Vu, Music Transformer
- Metrics: HR@10, NDCG@10
```

## 测试

```bash
# 运行所有测试
pytest tests/ -v

# 运行特定测试
pytest tests/test_models.py -v
```

## 开发

### 添加新的智能体

1. 在 `src/ai_scientist/agents/` 创建新文件
2. 实现智能体逻辑
3. 在 `orchestrator.py` 中集成
4. 编写测试

### 自定义提示词

修改 `src/ai_scientist/services/mimo_client.py` 中的 `system_prompt` 参数。

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！
