"""Compare multiple language models using the same evaluation dataset."""

from dataclasses import dataclass
from statistics import fmean

from evalforge.datasets import EvaluationCase
from evalforge.evaluation.engine import EvaluationEngine, EvaluationResult
from evalforge.providers.base import BaseProvider


@dataclass
class ModelComparison:
    """Aggregated benchmark results for one provider."""

    provider_name: str
    evaluations: list[EvaluationResult]
    average_instruction_compliance: float
    average_latency_seconds: float
    total_input_tokens: int
    total_output_tokens: int


def compare_models(
    providers: dict[str, BaseProvider],
    cases: list[EvaluationCase],
) -> list[ModelComparison]:
    """Evaluate each provider against the same evaluation cases."""

    if not providers:
        raise ValueError("At least one provider is required.")

    if not cases:
        raise ValueError("At least one evaluation case is required.")

    comparisons = []

    for provider_name, provider in providers.items():
        engine = EvaluationEngine(provider)
        evaluations = [
            engine.evaluate(
                prompt=case.prompt,
                required_items=case.required_items,
            )
            for case in cases
        ]

        compliance_scores = [
            result.metrics["instruction_compliance"].score
            for result in evaluations
        ]

        latencies = [
            result.latency_seconds
            for result in evaluations
        ]

        comparisons.append(
            ModelComparison(
                provider_name=provider_name,
                evaluations=evaluations,
                average_instruction_compliance=fmean(compliance_scores),
                average_latency_seconds=fmean(latencies),
                total_input_tokens=sum(
                    result.input_tokens for result in evaluations
                ),
                total_output_tokens=sum(
                    result.output_tokens for result in evaluations
                ),
            )
        )

    return comparisons
