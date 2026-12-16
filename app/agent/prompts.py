"""
提示词配置加载模块

每个业务大脑对应 app/prompt/ 下的一份 YAML 配置：
- kitchcore.yml：厨枢 KitchCore（经营端业务大脑）
- nutrimind.yml：膳思 NutriMind（C 端膳食业务大脑）

主智能体和子智能体分别读取其中的 main_agent / sub_agents 配置。
"""

from pathlib import Path
from typing import Any

import yaml

# 当前文件位于 app/agent/prompts.py，parents[1] 即 app 目录
app_root_path = Path(__file__).parents[1]
prompt_dir_path = app_root_path / "prompt"

# 目前支持的业务大脑标识，与 app/prompt/{brain}.yml 文件名一致
BRAIN_PROMPT_FILES = {
    "kitchcore": "kitchcore.yml",
    "nutrimind": "nutrimind.yml",
}


def load_yaml(file_path: Path) -> dict[str, Any]:
    """
    加载 YAML 配置文件

    :param file_path: YAML 文件路径
    :return: YAML 解析后的字典
    """
    with open(file_path, "r", encoding="utf-8") as f:
        # safe_load 只按数据解析 YAML，避免 yaml.load 可能触发的对象构造风险
        return yaml.safe_load(f)


def load_brain_prompts(brain: str) -> dict[str, Any]:
    """
    按业务大脑标识加载对应提示词配置

    :param brain: 业务大脑标识，例如 kitchcore / nutrimind
    :return: 包含 main_agent 与 sub_agents 的配置字典
    """
    file_name = BRAIN_PROMPT_FILES.get(brain)
    if not file_name:
        raise ValueError(f"未注册的业务大脑: {brain}")

    return load_yaml(prompt_dir_path / file_name)


def load_main_agent_config(brain: str) -> dict[str, Any]:
    """读取指定业务大脑的主智能体配置（name/code/system_prompt）"""
    return load_brain_prompts(brain)["main_agent"]


def load_sub_agents_config(brain: str) -> dict[str, Any]:
    """读取指定业务大脑的子智能体配置集合"""
    return load_brain_prompts(brain)["sub_agents"]
