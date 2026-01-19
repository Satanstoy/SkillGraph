# SkillGraph
SkillGraph is a LangGraph-powered Agent for real-time job market analysis. Designed for graduates, it utilizes MCP to decode recruitment signals via flexible LLM APIs (Custom Base URL/Key). By transforming job descriptions into prioritized skill roadmaps, it acts as a strategic compass to bridge the gap between academia and industry.

SkillGraph/
├── app/                    # 核心业务逻辑
│   ├── api/                # FastAPI 路由定义
│   │   └── v1/             # 接口版本控制
│   ├── agents/             # LangGraph 核心逻辑
│   │   ├── graph.py        # 状态机定义与编译
│   │   ├── nodes/          # 所有的节点逻辑 (Scraper, Parser, Analyst等)
│   │   └── state.py        # AgentState 状态定义
│   ├── core/               # 基础设施层
│   │   ├── llm_factory.py  # 动态初始化 LLM (处理 API Key/Base URL)
│   │   ├── config.py       # 环境配置管理
│   │   └── scoring.py      # 核心权重算法逻辑
│   ├── mcp/                # MCP 相关模块
│   │   ├── client.py       # 用于调用外部 MCP 服务器的客户端
│   │   └── custom_server.py # (可选) 你自定义的本地 MCP 服务
│   └── schema/             # Pydantic 模型 (请求/响应数据结构)
├── data/                   # 本地缓存、JD 样本或分析结果
├── docs/                   # 项目文档、架构图、README 补充
├── tests/                  # 单元测试与集成测试
├── .env.template           # 环境变量模板
├── .gitignore              # 忽略 venv、keys、pycache 等
├── requirements.txt        # 依赖列表
├── main.py                 # 项目启动入口 (FastAPI Entry)
└── README.md               # 项目主页