"""Export evaluation comparisons as structured JSON."""

import json
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path

from evalforge.evaluation.comparison import ModelComparison


def export_json(
    comparisons: list[ModelComparison],
    output_path: str | Path,
) -> Path:
    """Write model comparison results to a JSON report."""

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)

    report = {
        "project": "EvalForge",
        "report_version": "1.0",
        "generated_at": datetime.now(UTC).isoformat(),
        "comparisons": [
            asdict(comparison) for comparison in comparisons
        ],
    }

    with destination.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=2, ensure_ascii=False)

    return destination
