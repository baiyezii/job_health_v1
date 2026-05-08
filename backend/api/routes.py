from fastapi import APIRouter, Query
from graph.builder import agent_graph
from core.state import AgentState
from datetime import datetime
from core.memory import memory

router = APIRouter(prefix="/api/v1/agent", tags=["多智能体接口"])

@router.post("/run")
async def run_agent(
    user_id: str = Query(default="default_user"),
    user_input: str = Query(description="用户输入需求")
):
    init_state: AgentState = {
        "user_id": user_id,
        "user_input": user_input,
        "task_type": "both",
        "messages": [],
        "job_plan": "",
        "daily_todo": [],
        "progress_status": {},
        "health_suggest": "",
        "emotion_advice": "",
        "today_reflection": "",
        "optimize_suggestion": "",
        "final_report": "",
        "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "error_info": ""
    }

    result = agent_graph.invoke(init_state)
    history = memory.get_user_history(user_id)

    return {
        "code": 200,
        "message": "多智能体全链路协同执行完成",
        "data": result,
        "recent_history": history
    }

@router.get("/history")
async def get_history(user_id: str):
    return {"code":200, "data": memory.get_user_history(user_id)}