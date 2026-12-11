"""Evaluation engine and model comparison functionality."""

from evalforge.evaluation.comparison import (
    ModelComparison,
    compare_models,
)
from evalforge.evaluation.engine import (
    EvaluationEngine,
    EvaluationResult,
)

__all__ = [
    "EvaluationEngine",
    "EvaluationResult",
    "ModelComparison",
    "compare_models",
]
