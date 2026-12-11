"""Shared structures for evaluation metrics."""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class MetricResult:
    """Standardized result returned by an evaluation metric."""

    name: str
    score: float
    details: dict[str, Any] = field(default_factory=dict)
