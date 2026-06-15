"""
提示词加载代码
"""

from utils.config_handler import prompts_conf
from utils.path_tool import get_abs_path
from utils.logger_handler import logger

def load_prompts(prompt_conf: str):
    try:
        prompt_path = get_abs_path(prompts_conf[prompt_conf])
    except KeyError as e:
        logger.error(f"[load_prompts]在yaml配置项中没有{prompt_conf}配置项")
        raise

    try:
        return open(prompt_path, "r", encoding="utf-8").read()
    except Exception as e:
        logger.error(f"[load_prompts]解析系统提示词出错,{str(e)}")


if __name__ == '__main__':
    print(load_prompts("rag_summarize_prompt"))















