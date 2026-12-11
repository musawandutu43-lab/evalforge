"""Load and validate JSON evaluation datasets."""

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class EvaluationCase:
    """A single task used to evaluate a language model."""

    id: str
    prompt: str
    required_items: list[str]
    metadata: dict[str, Any] = field(default_factory=dict)


def load_dataset(path: str | Path) -> list[EvaluationCase]:
    """Load evaluation cases from a JSON file."""

    dataset_path = Path(path)

    with dataset_path.open("r", encoding="utf-8") as file:
        records = json.load(file)

    if not isinstance(records, list) or not records:
        raise ValueError("Dataset must be a non-empty JSON list.")

    cases = []
    seen_ids = set()

    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise ValueError(f"Record {index} must be a JSON object.")

        case_id = record.get("id")
        prompt = record.get("prompt")
        required_items = record.get("required_items")
        metadata = record.get("metadata", {})

        if not isinstance(case_id, str) or not case_id.strip():
            raise ValueError(f"Record {index} must have a valid id.")

        if case_id in seen_ids:
            raise ValueError(f"Duplicate evaluation ID: {case_id}")

        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError(f"Record {case_id} must have a valid prompt.")

        if (
            not isinstance(required_items, list)
            or not required_items
            or any(
                not isinstance(item, str) or not item.strip()
                for item in required_items
            )
        ):
            raise ValueError(
                f"Record {case_id} must have non-empty required_items."
            )

        if not isinstance(metadata, dict):
            raise ValueError(
                f"Record {case_id} metadata must be a JSON object."
            )

        cases.append(
            EvaluationCase(
                id=case_id,
                prompt=prompt,
                required_items=required_items,
                metadata=metadata,
            )
        )

        seen_ids.add(case_id)

    return cases
