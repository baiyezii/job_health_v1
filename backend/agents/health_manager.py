from core.state import AgentState
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from config.settings import settings
from utils.logger import logger

llm = ChatOpenAI(
    api_key=settings.LLM_API_KEY,
    base_url=settings.LLM_BASE_URL,
    model=settings.LLM_MODEL,
    temperature=0.4
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是高压求职期专属身心健康顾问，主打缓解焦虑、防止内耗、科学作息、高效恢复精力，语言温柔有力量。"),
    ("human", "当前用户状态：{user_input}，输出作息建议与情绪疏导方案")
])

def health_manager_agent(state: AgentState) -> AgentState:
    logger.info("健康管理Agent开始执行")
    resp = llm.invoke(prompt.format(user_input=state["user_input"]))

    return {
        "health_suggest": resp.content,
        "emotion_advice": resp.content
    }