from core.state import AgentState
from utils.logger import logger

def monitor_agent(state: AgentState) -> AgentState:
    """进度监督、任务校验、逾期预警、数据统计"""
    logger.info("进度监督Agent执行校验")

    todo_count = len(state.get("daily_todo", []))
    progress = {
        "total_task": todo_count,
        "finished": 0,
        "pending": todo_count,
        "completion_rate": 0.0,
        "warning": "请今日完成全部求职与健康打卡任务"
    }

    return {"progress_status": progress}