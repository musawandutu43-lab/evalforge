"""Tests for JSON and Markdown report generation."""

import json

from evalforge.datasets import EvaluationCase
from evalforge.evaluation import compare_models
from evalforge.providers.base import GenerationResult
from evalforge.reporting import export_json, export_markdown


class MockProvider:
    """Deterministic provider used for reporting tests."""

    def __init__(self, model, response, latency):
        self.model = model
        self.response = response
        self.latency = latency

    def generate(self, prompt):
        return GenerationResult(
            text=self.response,
            model=self.model,
            input_tokens=10,
            output_tokens=20,
            latency_seconds=self.latency,
        )


def create_comparisons():
    """Create predictable model comparison results."""

    cases = [
        EvaluationCase(
            id="EF-001",
            prompt="Explain three benefits of Python.",
            required_items=["automation", "data analysis"],
        )
    ]

    providers = {
        "openai": MockProvider(
            "gpt-test",
            "Python supports automation and data analysis.",
            0.5,
        ),
        "claude": MockProvider(
            "claude-test",
            "Python supports automation.",
            1.0,
        ),
    }

    return compare_models(providers, cases)


def test_export_json_creates_valid_report(tmp_path):
    """JSON export should preserve comparison and evaluation data."""

    comparisons = create_comparisons()
    output_path = tmp_path / "reports" / "results.json"

    result = export_json(comparisons, output_path)

    assert result == output_path
    assert output_path.exists()

    report = json.loads(output_path.read_text(encoding="utf-8"))

    assert report["project"] == "EvalForge"
    assert report["report_version"] == "1.0"
    assert "generated_at" in report
    assert len(report["comparisons"]) == 2

    openai = report["comparisons"][0]

    assert openai["provider_name"] == "openai"
    assert openai["average_instruction_compliance"] == 1.0
    assert openai["total_input_tokens"] == 10
    assert openai["total_output_tokens"] == 20

    evaluation = openai["evaluations"][0]

    assert evaluation["model"] == "gpt-test"
    assert evaluation["prompt"] == "Explain three benefits of Python."
    assert "instruction_compliance" in evaluation["metrics"]


def test_export_markdown_creates_readable_report(tmp_path):
    """Markdown export should include summary and evaluation details."""

    comparisons = create_comparisons()
    output_path = tmp_path / "reports" / "results.md"

    result = export_markdown(comparisons, output_path)

    assert result == output_path
    assert output_path.exists()

    report = output_path.read_text(encoding="utf-8")

    assert "# EvalForge Evaluation Report" in report
    assert "## Model Comparison Summary" in report
    assert "| Model | Instruction Compliance |" in report
    assert "openai" in report
    assert "claude" in report
    assert "100.00%" in report
    assert "50.00%" in report
    assert "gpt-test" in report
    assert "Explain three benefits of Python." in report
    assert "Python supports automation and data analysis." in report
    assert "**Input tokens:** 10" in report
    assert "**Output tokens:** 20" in report


def test_export_markdown_escapes_table_characters(tmp_path):
    """Markdown table values should escape pipes and line breaks."""

    from dataclasses import replace

    comparisons = create_comparisons()
    comparisons[0] = replace(
        comparisons[0],
        provider_name="open|ai\nprovider",
    )

    output_path = tmp_path / "escaped.md"
    export_markdown(comparisons, output_path)

    report = output_path.read_text(encoding="utf-8")

    assert "open\\|ai provider" in report
