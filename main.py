import uvicorn
import os
import logging
from contextlib import asynccontextmanager
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from app.schema.request import AnalyzeRequest
from app.agents.graph import app_graph
from login_helper import ensure_login  # 导入登录检查逻辑

load_dotenv()  # 加载 .env 变量

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时的操作：先确保 BOSS 直聘已登录
    logger.info("正在检查 BOSS 直聘登录状态...")
    await ensure_login()
    logger.info("登录检查完成，API 服务准备就绪。")
    yield
    # 关闭时的操作
    logger.info("正在关闭 API 服务...")

app = FastAPI(title="SkillGraph API", lifespan=lifespan)

@app.post("/analyze")
async def analyze_job(request: AnalyzeRequest):
    """
    接收请求，运行 LangGraph 状态机并返回分析结果。
    """
    logger.info(f"收到分析请求: {request.job_context[:50]}...")
    try:
        # 优先使用请求参数，否则读取环境变量
        api_key = request.api_key or os.getenv("OPENAI_API_KEY")
        base_url = request.base_url or os.getenv("OPENAI_BASE_URL")

        if not api_key:
            raise HTTPException(status_code=400, detail="API Key is missing")

        # 初始化状态
        initial_state = {
            "job_input": request.job_context,
            "llm_config": {
                "api_key": api_key,
                "base_url": base_url
            },
            "raw_content": "",
            "skills_analysis": {},
            "ranking_result": []
        }
        
        # 异步运行 Graph
        final_state = await app_graph.ainvoke(initial_state)
        
        return {
            "status": "success",
            "tech_ranking": final_state.get("ranking_result", [])
        }
    except Exception as e:
        import traceback
        traceback.print_exc()  # 在终端打印详细堆栈
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
