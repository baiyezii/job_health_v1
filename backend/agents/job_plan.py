from core.state import AgentState
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from config.settings import settings
from core.tools import tools
from utils.logger import logger

llm = ChatOpenAI(
    api_key=settings.LLM_API_KEY,
    base_url=settings.LLM_BASE_URL,
    model=settings.LLM_MODEL,
    temperature=settings.LLM_TEMPERATURE
).bind_tools(tools)

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是专业AI求职备考规划师，输出结构化、可落地、可执行的每日计划，杜绝空话。"),
    ("human", "用户求职需求：{user_input}，生成详细每日求职规划与待办清单")
])

def job_plan_agent(state: AgentState) -> AgentState:
    logger.info("求职规划Agent开始执行")
    chain = prompt | llm

    resp = chain.invoke({"user_input": state["user_input"]})

    return {
        "job_plan": resp.content,
        "daily_todo": [item.strip() for item in resp.content.split("\n") if item.strip()]
    }