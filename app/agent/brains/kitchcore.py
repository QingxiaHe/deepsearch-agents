"""
厨枢 KitchCore 主智能体

经营端业务大脑：面向餐饮经营者，负责库存、配方、排餐、出餐调度、
成本核算、经营分析、食材标签等后厨经营任务。
"""

from app.agent.brains.factory import build_brain

BRAIN_ID = "kitchcore"

kitchcore_bundle = build_brain(BRAIN_ID)
kitchcore_agent = kitchcore_bundle["agent"]
kitchcore_config = kitchcore_bundle["prompt_config"]
