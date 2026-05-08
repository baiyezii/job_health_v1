from typing import TypedDict, Annotated, Literal
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    # 用户基础上下文
    user_id: str
    user_input: str
    task_type: Literal["job", "health", "both", "review"] # 意图分类

    # 全局消息上下文
    messages: Annotated[list, add_messages]

    # 各Agent独立输出字段
    job_plan: str
    daily_todo: list
    progress_status: dict
    health_suggest: str
    emotion_advice: str
    today_reflection: str
    optimize_suggestion: str

    # 最终产出
    final_report: str

    # 系统元数据
    create_time: str
    error_info: str