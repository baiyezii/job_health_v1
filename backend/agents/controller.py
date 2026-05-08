from core.state import AgentState
from core.exceptions import StateProcessError
from utils.logger import logger

def controller_agent(state: AgentState) -> AgentState:
    """
    总调度中枢Agent
    1. 意图识别分类
    2. 任务动态分发
    3. 全局初始化
    """
    logger.info(f"调度Agent接收用户输入：{state['user_input']}")

    user_input = state["user_input"].lower()

    # 意图识别 面试核心：动态路由
    if "求职" in user_input or "学习" in user_input or "刷题" in user_input:
        task_type = "job"
    elif "健康" in user_input or "作息" in user_input or "焦虑" in user_input or "睡眠" in user_input:
        task_type = "health"
    elif "复盘" in user_input or "总结" in user_input:
        task_type = "review"
    else:
        task_type = "both"

    logger.info(f"识别用户任务类型：{task_type}")

    return {
        "task_type": task_type,
        "create_time": state["create_time"],
        "error_info": ""
    }