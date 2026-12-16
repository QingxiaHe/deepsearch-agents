"""
数据库查询子智能体构建模块

将某个业务大脑的 db 子智能体配置与 MySQL 查询工具组装成 DeepAgents
可识别的字典式子智能体。主智能体根据 description 决定是否把结构化数据
查询任务分派给它。
"""

from typing import Any

from app.tools.db_tools import execute_sql_query, get_table_data, list_sql_tables


def build_database_query_agent(config: dict[str, Any]) -> dict[str, Any]:
    """
    按提示词配置构建数据库查询子智能体

    :param config: 对应业务大脑 YAML 中 sub_agents.db 的配置
    :return: DeepAgents 子智能体配置字典
    """
    # 数据库助手必须按“列出表 -> 预览表数据 -> 执行 SQL”的顺序获取真实上下文
    return {
        "name": config["name"],
        "description": config["description"],
        "system_prompt": config["system_prompt"],
        "tools": [list_sql_tables, get_table_data, execute_sql_query],
    }
