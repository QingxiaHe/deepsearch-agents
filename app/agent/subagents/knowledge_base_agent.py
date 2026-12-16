"""
RAGFlow 知识库子智能体构建模块

将某个业务大脑的 ragflow 子智能体配置与 RAGFlow 工具组装成 DeepAgents
可识别的字典式子智能体。它遵循“先查助手列表 -> 再向指定助手提问”的工作顺序。
"""

from typing import Any

from app.tools.ragflow_tools import create_ask_delete, get_assistant_list


def build_knowledge_base_agent(config: dict[str, Any]) -> dict[str, Any]:
    """
    按提示词配置构建 RAGFlow 知识库子智能体

    :param config: 对应业务大脑 YAML 中 sub_agents.ragflow 的配置
    :return: DeepAgents 子智能体配置字典
    """
    return {
        "name": config["name"],
        "description": config["description"],
        "system_prompt": config["system_prompt"],
        "tools": [get_assistant_list, create_ask_delete],
    }
