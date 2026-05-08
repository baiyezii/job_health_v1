from langgraph.graph import StateGraph, END
from langgraph.graph import END, StateGraph, MessagesState
from core.state import AgentState
from agents.controller import controller_agent
from agents.job_plan import job_plan_agent
from agents.health_manager import health_manager_agent
from agents.monitor import monitor_agent
from agents.review import review_agent
from config.settings import settings
from utils.logger import logger

def route_by_task_type(state: AgentState):
    """面试核心：条件分支路由"""
    task_type = state["task_type"]
    if task_type == "job":
        return "only_job"
    elif task_type == "health":
        return "only_health"
    elif task_type == "review":
        return "direct_review"
    return "all_parallel"


def build_agent_graph():
    from langgraph.constants import Send

    def parallel_node(state):
        return [Send("job_plan", state), Send("health", state)]

    workflow = StateGraph(AgentState)

    # 注册全部节点
    workflow.add_node("controller", controller_agent)
    workflow.add_node("job_plan", job_plan_agent)
    workflow.add_node("health", health_manager_agent)
    workflow.add_node("monitor", monitor_agent)
    workflow.add_node("review", review_agent)
    workflow.add_node("parallel_node", parallel_node)

    # 入口
    workflow.set_entry_point("controller")

    # 条件路由
    workflow.add_conditional_edges(
        "controller",
        route_by_task_type,
        {
            "only_job": "job_plan",
            "only_health": "health",
            "direct_review": "review",
            "all_parallel": "parallel_node" # 面试加分：多节点并行执行
        }
    )

    # 统一收敛流程
    workflow.add_edge("job_plan", "monitor")
    workflow.add_edge("health", "monitor")
    workflow.add_edge("monitor", "review")
    workflow.add_edge("review", END)

    logger.info("LangGraph工业级工作流构建完成")
    return workflow.compile()

# 全局单例图
agent_graph = build_agent_graph()