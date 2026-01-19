import json
import logging
from app.agents.state import SkillGraphState
from app.core.llm_factory import get_llm
from langchain_core.messages import HumanMessage

logger = logging.getLogger(__name__)

async def analyze_node(state: SkillGraphState) -> SkillGraphState:
    """
    调用 LLM 解析文本，提取技能信息。
    """
    logger.info("--- 开始解析技能 ---")
    raw_content = state.get("raw_content", "")
    llm_config = state.get("llm_config", {})
    
    llm = await get_llm(
        api_key=llm_config.get("api_key"),
        base_url=llm_config.get("base_url")
    )
    
    prompt = f"""
    你是一名专业的技术猎头。以下是从招聘平台实时抓取的关于“{state.get('job_input')}”的多个职位描述(JD)样本。
    
    请你执行以下任务：
    1. 仔细阅读所有样本，统计其中出现的技术栈、工具和技能。
    2. **严禁使用你的内置知识进行猜测**，必须完全基于提供的文本进行频率统计。
    3. 计算每个技能的权重：频率越高、且在 JD 中位置越靠前的技能，重要性(importance)越高。
    4. 返回简体中文结果。
    
    返回 JSON 格式，包含 'skills' 列表，每个元素包含 'name' 和 'importance' (1-10)。
    
    JD 样本数据:
    {raw_content}
    """
    
    response = await llm.ainvoke([HumanMessage(content=prompt)])
    
    # 记录 LLM 响应到调试日志
    try:
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] NODE: analyze_node | LLM_RESPONSE:\n{response.content}\n{'='*50}\n"
        with open("data/debug.log", "a", encoding="utf-8") as f:
            f.write(log_entry)
    except Exception as e:
        logger.error(f"记录调试日志失败: {str(e)}")

    # 简单解析 JSON (实际中应使用 PydanticOutputParser)
    try:
        # 寻找 JSON 块
        content = response.content
        
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0].strip()
        elif "{" in content and "}" in content:
            # 尝试提取第一个 { 到最后一个 } 之间的内容
            start = content.find("{")
            end = content.rfind("}") + 1
            content = content[start:end]
            
        state["skills_analysis"] = json.loads(content)
        logger.info(f"成功解析出 {len(state['skills_analysis'].get('skills', []))} 个技能")
    except Exception as e:
        logger.error(f"解析 JSON 失败: {str(e)}")
        state["skills_analysis"] = {"skills": []}
        
    return state
