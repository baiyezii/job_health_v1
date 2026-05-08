from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router
from utils.logger import logger

app = FastAPI(
    title="求职健康平衡监督多Agent系统",
    description="LangGraph+LangChain工业级多智能体面试项目",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(router)

@app.get("/")
async def root():
    logger.info("系统健康检查访问")
    return {"status":"running", "tip":"工业级多Agent系统已就绪"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)