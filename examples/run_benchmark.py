"""Run the EvalForge 20-example benchmark against OpenAI and Claude."""

import os
from pathlib import Path

from dotenv import load_dotenv

from evalforge.datasets import load_dataset
from evalforge.evaluation import compare_models
from evalforge.providers import ClaudeProvider, OpenAIProvider
from evalforge.reporting import export_json, export_markdown


def main():
    """Load the benchmark, evaluate providers, and export reports."""

    project_root = Path(__file__).resolve().parents[1]

    load_dotenv(project_root / ".env", override=True)

    required_keys = [
        "OPENAI_API_KEY",
        "ANTHROPIC_API_KEY",
    ]

    missing_keys = [
        key for key in required_keys if not os.getenv(key)
    ]

    if missing_keys:
        raise RuntimeError(
            "Missing API credentials: "
            + ", ".join(missing_keys)
            + ". Configure them in your project .env file."
        )

    dataset_path = project_root / "datasets" / "benchmark_20.json"
    cases = load_dataset(dataset_path)

    providers = {
        "OpenAI": OpenAIProvider(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
        ),
        "Claude": ClaudeProvider(
            model=os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-5")
        ),
    }

    print(f"Running EvalForge benchmark with {len(cases)} examples.")
    print("Evaluating OpenAI and Claude...\n")

    comparisons = compare_models(providers, cases)

    reports_directory = project_root / "reports"

    json_path = export_json(
        comparisons,
        reports_directory / "benchmark_20.json",
    )

    markdown_path = export_markdown(
        comparisons,
        reports_directory / "benchmark_20.md",
    )

    print("\nBENCHMARK RESULTS")
    print("=" * 60)

    for comparison in comparisons:
        print(f"\nProvider: {comparison.provider_name}")
        print(
            "Average instruction compliance: "
            f"{comparison.average_instruction_compliance:.2%}"
        )
        print(
            "Average latency: "
            f"{comparison.average_latency_seconds:.3f} seconds"
        )
        print(f"Input tokens: {comparison.total_input_tokens}")
        print(f"Output tokens: {comparison.total_output_tokens}")

    print("\nREPORTS GENERATED")
    print(f"JSON: {json_path}")
    print(f"Markdown: {markdown_path}")


if __name__ == "__main__":
    main()
