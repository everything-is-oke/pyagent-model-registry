"""ML model registry that tracks experiments, versions, metrics, and manages model promotion through staging environments"""

from .core import ModelRegistry

__all__ = ["ModelRegistry"]
__version__ = "1.0.0"
