from core.state import AgentState
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from config.settings import settings
from core.memory import memory
from utils.logger import logger

llm = ChatOpenAI(
    api_key=settings.LLM_API_KEY,
    base_url=settings.LLM_BASE_URL,
    model=settings.LLM_MODEL,
    temperature=0.3
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是深度复盘反思专家，基于今日求职、健康、监督全部数据，做客观总结、效率评估、问题归因、给出精准可落地的明日优化方案，即经典Reflection自省链路。"),
    ("human", """
    求职计划：{job_plan}
    健康建议：{health_suggest}
    进度状态：{progress_status}

    输出：今日复盘总结 + 核心问题 + 明日优化建议
    """)
])

def review_agent(state: AgentState) -> AgentState:
    logger.info("复盘反思Agent启动自省流程")

    resp = llm.invoke(prompt.format(
        job_plan=state["job_plan"],
        health_suggest=state["health_suggest"],
        progress_status=str(state["progress_status"])
    ))

    full_report = f"""
# 求职健康平衡 每日综合报告
生成时间：{state['create_time']}

## 📋 求职备考规划
{state['job_plan']}

## 💚 身心健康方案
{state['health_suggest']}

## 👀 执行进度监督
{state['progress_status']}

## 🔁 AI深度复盘反思
{resp.content}
    """.strip()

    # 保存历史记忆
    memory.save_history(state["user_id"], state["user_input"], full_report)

    return {
        "today_reflection": resp.content,
        "optimize_suggestion": resp.content,
        "final_report": full_report
    }