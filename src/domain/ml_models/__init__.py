"""
CMC LLM Platform - ML Models Integration Module
Integrated from GitHub open-source models
"""

__version__ = "2.0.0"
__all__ = [
    "molecule_recognition",
    "impurity_prediction", 
    "retention_time_prediction",
    "analytical_method_design",
    "doe_optimization",
    "synthesis_planning",
    "cmc_registration"
]

def get_platform_info():
    return {
        "name": "CMC LLM Platform",
        "version": "2.0.0",
        "status": "active",
        "capabilities": __all__
    }
