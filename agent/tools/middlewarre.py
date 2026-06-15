from langchain.agents import AgentState
from langchain.agents.middleware import wrap_tool_call, dynamic_prompt, ModelRequest, wrap_model_call, before_model
from langchain_core.messages import ToolMessage
from langgraph.prebuilt.tool_node import ToolCallRequest
from typing import Callable
from langgraph.types import Command
from langgraph.runtime import Runtime

from utils.logger_handler import logger
from utils.prompt_loader import load_prompts


# 工具执行的监控
@wrap_tool_call
def monitor_tool(
        request: ToolCallRequest, # 请求的数据封装
        handler: Callable[[ToolCallRequest], ToolMessage | Command] # 执行的函数本身
):
    logger.info(f"[tool monitor] 执行工具：{request.tool_call['name']}")
    logger.info(f"[tool monitor] 传入参数：{request.tool_call['args']}")
    try:

        res = handler(request)
        logger.info(f"[tool monitor] 工具：{request.tool_call['name']}执行成功")

        if request.tool_call["name"] == "file_context_for_report":
            request.runtime.context["report"] = True

        return res
    except Exception as e:
        logger.error(f"[tool monitor] 工具：{request.tool_call['name']}调用失败，原因：{str(e)}")
        raise e


# 在模型执行前输出日志
@before_model
def log_before_model(
        state: AgentState, # 整个agent只能体中的状态记录
        runtime: Runtime, # 记录了整个执行过程中的上下文信息
):
    logger.info(f"[log_before_model]即将调用模型，带有{len(state['messages'])}条消息")
    logger.info(f"[log_before_model] | {type(state['messages'][-1]).__name__} | {state['messages'][-1].content.strip()}")
    return None

# 动态切换提示词
@dynamic_prompt # 每一次在调用提示词之前，调用此函数
def report_prompt_switch(request: ModelRequest):
    is_report = request.runtime.context.get("report", False)
    if is_report:
        print("*"*30)
        return load_prompts("report_prompt_path")

    return load_prompts("main_prompt_path")












