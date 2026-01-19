from typing import TypedDict, List, Dict, Any, Optional

class SkillGraphState(TypedDict):
    """
    SkillGraph Agent 的状态定义。
    """
    job_input: str              # 岗位名或 JD URL
    raw_content: str            # 抓取到的原始网页内容
    skills_analysis: Dict[str, Any] # 解析后的技能 JSON (包含技术栈、频率等)
    ranking_result: List[Dict[str, Any]] # 最终排序结果
    llm_config: Dict[str, str]  # 存储 api_key 和 base_url
