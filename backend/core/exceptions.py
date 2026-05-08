class AgentBaseError(Exception):
    """Agent系统全局基础异常"""
    pass

class LLMCallError(AgentBaseError):
    """大模型调用失败异常"""
    pass

class StateProcessError(AgentBaseError):
    """状态处理异常"""
    pass