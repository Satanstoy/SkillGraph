from langgraph.graph import StateGraph, START, END
from app.agents.state import SkillGraphState
from app.agents.nodes.fetch_node import fetch_node
from app.agents.nodes.analyze_node import analyze_node
from app.agents.nodes.rank_node import rank_node

def create_graph():
    """
    创建并编译 SkillGraph 状态机。
    """
    workflow = StateGraph(SkillGraphState)
    
    # 添加节点
    workflow.add_node("fetch", fetch_node)
    workflow.add_node("analyze", analyze_node)
    workflow.add_node("rank", rank_node)
    
    # 设置边
    workflow.add_edge(START, "fetch")
    workflow.add_edge("fetch", "analyze")
    workflow.add_edge("analyze", "rank")
    workflow.add_edge("rank", END)
    
    return workflow.compile()

# 导出编译后的 graph
app_graph = create_graph()
