"""Export evaluation comparisons as readable Markdown reports."""

from pathlib import Path

from evalforge.evaluation.comparison import ModelComparison


def _escape_markdown(value: str) -> str:
    """Escape characters that could disrupt Markdown tables."""

    return (
        value.replace("\\", "\\\\")
        .replace("|", "\\|")
        .replace("\n", " ")
        .replace("\r", " ")
    )


def export_markdown(
    comparisons: list[ModelComparison],
    output_path: str | Path,
) -> Path:
    """Write model comparison results to a Markdown report."""

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# EvalForge Evaluation Report",
        "",
        "## Model Comparison Summary",
        "",
        "| Model | Instruction Compliance | Avg. Latency (s) | "
        "Input Tokens | Output Tokens |",
        "|---|---:|---:|---:|---:|",
    ]

    for comparison in comparisons:
        lines.append(
            f"| {_escape_markdown(comparison.provider_name)} "
            f"| {comparison.average_instruction_compliance:.2%} "
            f"| {comparison.average_latency_seconds:.3f} "
            f"| {comparison.total_input_tokens} "
            f"| {comparison.total_output_tokens} |"
        )

    for comparison in comparisons:
        lines.extend([
            "",
            f"## Evaluation Details: {_escape_markdown(comparison.provider_name)}",
            "",
        ])

        for index, evaluation in enumerate(comparison.evaluations, start=1):
            compliance = evaluation.metrics.get("instruction_compliance")

            lines.extend([
                f"### Evaluation {index}",
                "",
                f"- **Model:** {_escape_markdown(evaluation.model)}",
                f"- **Instruction compliance:** "
                f"{compliance.score:.2%}" if compliance else
                "- **Instruction compliance:** Not available",
                f"- **Latency:** {evaluation.latency_seconds:.3f} seconds",
                f"- **Input tokens:** {evaluation.input_tokens}",
                f"- **Output tokens:** {evaluation.output_tokens}",
                "",
                "**Prompt**",
                "",
                evaluation.prompt,
                "",
                "**Response**",
                "",
                evaluation.response,
                "",
            ])

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text("\n".join(lines), encoding="utf-8")

    return destination
