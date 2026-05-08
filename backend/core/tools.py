from langchain.tools import tool
from datetime import datetime

@tool
def get_current_time() -> str:
    """获取当前北京时间"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@tool
def calculate_schedule(hours_per_day:int) -> str:
    """根据每日可用学习时长，智能拆分求职时间段"""
    base = ["八股复习", "项目迭代", "算法刷题", "面试模拟"]
    avg = round(hours_per_day / len(base), 1)
    return f"每日{hours_per_day}小时分配：{' / '.join([f'{i}: {avg}h' for i in base])}"

tools = [get_current_time, calculate_schedule]