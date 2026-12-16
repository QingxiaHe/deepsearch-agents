"""
业务大脑注册表

统一管理平台下的多个业务大脑主智能体，供 API 层按 brain 标识选择入口。
当前包含：
- kitchcore：厨枢 KitchCore（经营端业务大脑）
- nutrimind：膳思 NutriMind（C 端膳食业务大脑）
"""

from typing import Any

from app.agent.brains.kitchcore import kitchcore_bundle
from app.agent.brains.nutrimind import nutrimind_bundle

BRAINS: dict[str, dict[str, Any]] = {
    "kitchcore": {
        "agent": kitchcore_bundle["agent"],
        "config": kitchcore_bundle["prompt_config"],
    },
    "nutrimind": {
        "agent": nutrimind_bundle["agent"],
        "config": nutrimind_bundle["prompt_config"],
    },
}

# 未显式指定 brain 时的默认大脑，保持原 /api/task 调用方兼容
DEFAULT_BRAIN = "nutrimind"

BRAIN_IDS = tuple(BRAINS.keys())


def get_brain(brain: str) -> dict[str, Any]:
    """
    按标识获取业务大脑执行资源

    :param brain: 业务大脑标识
    :return: 包含 agent 与 config 的字典
    :raises ValueError: 标识未注册时抛出
    """
    if brain not in BRAINS:
        raise ValueError(f"未注册的业务大脑: {brain}，可选值: {', '.join(BRAIN_IDS)}")
    return BRAINS[brain]


def list_brains() -> list[dict[str, str]]:
    """返回业务大脑元信息，供前端展示产品入口"""
    result = []
    for brain_id, bundle in BRAINS.items():
        main_cfg = bundle["config"]["main_agent"]
        result.append(
            {
                "id": brain_id,
                "name": main_cfg.get("name", brain_id),
                "code": main_cfg.get("code", ""),
            }
        )
    return result
