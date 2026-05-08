from pydantic_settings import BaseSettings
from pydantic import Field
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseSettings):
    # LLM大模型配置 支持OpenAI/DeepSeek/通义千问/本地模型
    LLM_API_KEY: str = Field(default="")
    LLM_BASE_URL: str = Field(default="https://api.deepseek.com/v1")
    LLM_MODEL: str = Field(default="deepseek-chat")
    LLM_TEMPERATURE: float = Field(default=0.3) # 低温度减少幻觉

    # 系统配置
    TIMEZONE: str = "Asia/Shanghai"
    MAX_RETRY_TIMES: int = 3
    PARALLEL_ENABLE: bool = True

    # 持久化配置
    DB_PATH: str = "./storage/agent_memory.db"

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()