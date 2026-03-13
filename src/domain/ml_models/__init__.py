"""
CMC LLM Platform - 完整模块集成
"""

__version__ = "1.0.0"

# 分子识别
from .molecule_recognition import MoleculeRecognitionEngine
# 杂质预测
from .impurity_prediction import ReactionPredictorEngine
# 保留时间预测
from .retention_time_prediction import RetentionTimeEngine
# DOE设计
from .doe_design import DOEEngine
# 合成规划
from .synthesis_planning import SynthesisEngine
# 注册资料
from .cmc_knowledge import CMCRegistryGenerator

__all__ = [
    "MoleculeRecognitionEngine",
    "ReactionPredictorEngine", 
    "RetentionTimeEngine",
    "DOEEngine",
    "SynthesisEngine",
    "CMCRegistryGenerator"
]
