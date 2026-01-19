import logging
from app.agents.state import SkillGraphState

logger = logging.getLogger(__name__)

async def rank_node(state: SkillGraphState) -> SkillGraphState:
    """
    运行算法计算权重并排序。
    """
    logger.info("--- 开始技能排序 ---")
    skills_analysis = state.get("skills_analysis", {})
    skills = skills_analysis.get("skills", [])
    
    # 简单的排序逻辑 (基于 importance)
    ranked_skills = sorted(skills, key=lambda x: x.get("importance", 0), reverse=True)
    
    state["ranking_result"] = ranked_skills
    logger.info(f"排序完成，前三名: {[s['name'] for s in ranked_skills[:3]]}")
    return state
