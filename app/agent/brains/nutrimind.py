"""
膳思 NutriMind 主智能体

C 端膳食业务大脑：面向个人用户，负责个人配餐、膳食问答、饮食目标管理、
饮食分析、饮食推荐等膳食健康任务。
"""

from app.agent.brains.factory import build_brain

BRAIN_ID = "nutrimind"

nutrimind_bundle = build_brain(BRAIN_ID)
nutrimind_agent = nutrimind_bundle["agent"]
nutrimind_config = nutrimind_bundle["prompt_config"]
