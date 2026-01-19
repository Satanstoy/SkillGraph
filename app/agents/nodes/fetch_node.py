import logging
from app.agents.state import SkillGraphState
from app.mcp.client import search_jobs, search_boss_zhipin

logger = logging.getLogger(__name__)

async def fetch_node(state: SkillGraphState) -> SkillGraphState:
    """
    直接调用本地 CDP 抓取逻辑。
    """
    logger.info("--- 执行接管式数据抓取 ---")
    job_input = state.get("job_input", "").strip()
    
    content = ""
    # 不再使用 .ainvoke，直接异步调用函数
    if job_input.startswith("http"):
        content = await search_jobs(job_input)
    elif len(job_input) < 20:
        content = await search_boss_zhipin(job_input)
    else:
        content = job_input

    # 验证码检测
    if "about:blank" in content or "验证码" in content:
        state["raw_content"] = "ACTION_REQUIRED: 浏览器被拦截，请在手动打开的 Chrome 中处理。"
    else:
        state["raw_content"] = content
        logger.info(f"抓取完成，数据长度: {len(content)}")
        
    return state