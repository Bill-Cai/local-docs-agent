# Local Docs Agent

本项目是一个本地技术文档智能检索与问答 Agent，支持将本地 Markdown/TXT 文档嵌入向量数据库，通过大模型（如 DeepSeek API）实现基于文档的智能问答。

## 功能简介
- 支持本地文档自动加载与向量化
- 基于 FAISS 实现高效语义检索
- 支持 DeepSeek API 作为 LLM 后端
- 日志记录检索与问答全过程
- 命令行交互式问答

## 依赖环境
- Python 3.8+
- 主要依赖：
  - langchain
  - sentence-transformers
  - faiss-cpu
  - requests
  - fastapi
  - uvicorn
  - python-dotenv

## 快速开始
1. 安装依赖：
   ```bash
   uv init
   uv venv
   uv sync
   ```
2. 配置 DeepSeek API Key：
   在项目根目录新建 `.env` 文件，内容如下：
   ```env
   DEEPSEEK_API_KEY=你的API密钥
   ```
3. 准备本地文档：
   - 将 Markdown 或 TXT 文档放入 `local-docs/` 目录
4. 启动问答 Agent：
   ```bash
   python app.py
   ```
5. 按提示输入你的问题，Agent 会基于本地文档检索并调用大模型生成答案。

## 目录结构
```
local-docs-agent/
├─ agent/           # Agent 相关核心代码
├─ local-docs/      # 存放本地文档
├─ data/            # 向量数据库等数据
├─ log/             # 日志文件
├─ app.py           # 启动入口
├─ requirements.txt # 依赖
└─ README.md
```

## 参考
- [FAISS](https://github.com/facebookresearch/faiss)
- [sentence-transformers](https://www.sbert.net/)
- [DeepSeek](https://deepseek.com/)

---
如需扩展 Web 端、支持更多文档格式或模型，欢迎二次开发！
