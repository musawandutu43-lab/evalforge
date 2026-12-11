import pytest

from evalforge.datasets import EvaluationCase
from evalforge.evaluation import compare_models
from evalforge.providers.base import GenerationResult


class MockProvider:
    def __init__(self, model, response, input_tokens, output_tokens, latency):
        self.model = model
        self.response = response
        self.input_tokens = input_tokens
        self.output_tokens = output_tokens
        self.latency = latency

    def generate(self, prompt):
        return GenerationResult(
            text=self.response,
            model=self.model,
            input_tokens=self.input_tokens,
            output_tokens=self.output_tokens,
            latency_seconds=self.latency,
        )


def test_compare_multiple_models():
    cases = [
        EvaluationCase(
            id="EF-001",
            prompt="Explain Python.",
            required_items=["Python", "automation"],
        ),
        EvaluationCase(
            id="EF-002",
            prompt="Explain data science.",
            required_items=["data analysis", "visualization"],
        ),
    ]

    providers = {
        "openai": MockProvider(
            "gpt-test",
            "Python supports automation and data analysis.",
            10,
            20,
            0.5,
        ),
        "claude": MockProvider(
            "claude-test",
            "Python supports automation.",
            15,
            25,
            1.0,
        ),
    }

    results = compare_models(providers, cases)

    assert len(results) == 2

    openai = results[0]
    claude = results[1]

    assert openai.provider_name == "openai"
    assert openai.average_instruction_compliance == 0.75
    assert openai.average_latency_seconds == 0.5
    assert openai.total_input_tokens == 20
    assert openai.total_output_tokens == 40

    assert claude.provider_name == "claude"
    assert claude.average_instruction_compliance == 0.5
    assert claude.average_latency_seconds == 1.0
    assert claude.total_input_tokens == 30
    assert claude.total_output_tokens == 50


def test_comparison_rejects_empty_providers():
    with pytest.raises(ValueError, match="provider"):
        compare_models({}, [
            EvaluationCase(
                id="EF-001",
                prompt="Test",
                required_items=["test"],
            )
        ])


def test_comparison_rejects_empty_dataset():
    provider = MockProvider(
        "mock",
        "Test response",
        10,
        10,
        0.5,
    )

    with pytest.raises(ValueError, match="evaluation case"):
        compare_models({"mock": provider}, [])
