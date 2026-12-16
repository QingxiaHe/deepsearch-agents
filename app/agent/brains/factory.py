"""
业务大脑主智能体组装工厂

两类业务大脑共用同一套组装逻辑，只是提示词与子智能体配置来自不同的 YAML：
- 厨枢 KitchCore：经营端业务大脑
- 膳思 NutriMind：C 端膳食业务大脑

每个大脑独立持有一个 DeepAgent 与 InMemorySaver，会话上下文互不共享。
"""

from typing import Any

from deepagents import create_deep_agent
from langgraph.checkpoint.memory import InMemorySaver

from app.agent.llm import model
from app.agent.prompts import load_brain_prompts
from app.agent.subagents.database_query_agent import build_database_query_agent
from app.agent.subagents.knowledge_base_agent import build_knowledge_base_agent
from app.agent.subagents.network_search_agent import build_network_search_agent

# 文件类工具由主智能体直接掌握，负责读取上传附件和生成最终交付文档
from app.tools.markdown_tools import generate_markdown
from app.tools.pdf_tools import convert_md_to_pdf
from app.tools.upload_file_read_tool import read_file_content


def build_brain(brain: str) -> dict[str, Any]:
    """
    按业务大脑标识组装主智能体

    主智能体是调度中心，工具只放最终交付相关的文件工具，专家子智能体通过
    subagents 注入；checkpointer 用于按 thread_id 保存同一会话的执行上下文。

    :param brain: 业务大脑标识，例如 kitchcore / nutrimind
    :return: 包含 agent 与 prompt_config 的字典
    """
    prompt_config = load_brain_prompts(brain)
    sub_agents_config = prompt_config["sub_agents"]

    agent = create_deep_agent(
        model=model,
        system_prompt=prompt_config["main_agent"]["system_prompt"],
        tools=[generate_markdown, convert_md_to_pdf, read_file_content],
        checkpointer=InMemorySaver(),
        subagents=[
            build_database_query_agent(sub_agents_config["db"]),
            build_network_search_agent(sub_agents_config["tavily"]),
            build_knowledge_base_agent(sub_agents_config["ragflow"]),
        ],
    )

    return {"agent": agent, "prompt_config": prompt_config}
