from evalforge.evaluation import EvaluationEngine
from evalforge.providers.base import GenerationResult


class MockProvider:
    """Simulates an LLM provider without making API calls."""

    def generate(self, prompt: str) -> GenerationResult:
        return GenerationResult(
            text="Python supports data analysis and automation.",
            model="mock-model",
            input_tokens=12,
            output_tokens=18,
            latency_seconds=0.25,
        )


def test_evaluation_engine_generates_and_scores_response():
    engine = EvaluationEngine(provider=MockProvider())

    result = engine.evaluate(
        prompt="Explain Python's uses.",
        required_items=["Python", "data analysis", "automation"],
    )

    assert result.model == "mock-model"
    assert result.response == (
        "Python supports data analysis and automation."
    )
    assert result.input_tokens == 12
    assert result.output_tokens == 18
    assert result.latency_seconds == 0.25

    assert result.metrics["instruction_compliance"].score == 1.0


def test_evaluation_result_converts_to_dictionary():
    engine = EvaluationEngine(provider=MockProvider())

    result = engine.evaluate(
        prompt="Explain Python's uses.",
        required_items=["Python", "automation"],
    )

    data = result.to_dict()

    assert data["model"] == "mock-model"
    assert data["input_tokens"] == 12
    assert data["metrics"]["instruction_compliance"]["score"] == 1.0
