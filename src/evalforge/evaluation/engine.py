"""Core evaluation engine."""

from dataclasses import asdict, dataclass

from evalforge.metrics import (
    MetricResult,
    instruction_compliance_score,
)
from evalforge.providers.base import BaseProvider


@dataclass
class EvaluationResult:
    """Contains the complete result of one model evaluation."""

    model: str
    prompt: str
    response: str
    input_tokens: int
    output_tokens: int
    latency_seconds: float
    metrics: dict[str, MetricResult]

    def to_dict(self) -> dict:
        """Convert the evaluation result into a serializable dictionary."""
        return asdict(self)


class EvaluationEngine:
    """Coordinates model generation and response evaluation."""

    def __init__(self, provider: BaseProvider):
        self.provider = provider

    def evaluate(
        self,
        prompt: str,
        required_items: list[str],
    ) -> EvaluationResult:
        """Generate a response and evaluate its instruction compliance."""

        generation = self.provider.generate(prompt)

        compliance = instruction_compliance_score(
            response=generation.text,
            required_items=required_items,
        )

        return EvaluationResult(
            model=generation.model,
            prompt=prompt,
            response=generation.text,
            input_tokens=generation.input_tokens,
            output_tokens=generation.output_tokens,
            latency_seconds=generation.latency_seconds,
            metrics={
                "instruction_compliance": compliance,
            },
        )
