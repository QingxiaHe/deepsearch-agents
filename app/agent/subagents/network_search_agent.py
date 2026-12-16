"""
网络搜索子智能体构建模块

将某个业务大脑的 tavily 子智能体配置与 internet_search 工具组装成
DeepAgents 可识别的字典式子智能体。主智能体根据 description 决定是否把
公开网络信息查询任务分派给它。
"""

from typing import Any

from app.tools.tavily_tool import internet_search


def build_network_search_agent(config: dict[str, Any]) -> dict[str, Any]:
    """
    按提示词配置构建网络搜索子智能体

    :param config: 对应业务大脑 YAML 中 sub_agents.tavily 的配置
    :return: DeepAgents 子智能体配置字典
    """
    return {
        "name": config["name"],
        "description": config["description"],
        "system_prompt": config["system_prompt"],
        "tools": [internet_search],
    }
