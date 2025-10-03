"""
Agent 2: Experiment Designer
Designs experiments based on hypotheses from Agent 1
"""

from .hypothesis_decomposer import HypothesisDecomposer
from .protocol_generator import ProtocolGenerator
from .collaboration_manager import CollaborationManager

__version__ = "1.0.0"
__all__ = [
    "HypothesisDecomposer",
    "ProtocolGenerator", 
    "CollaborationManager"
]