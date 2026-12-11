"""Instruction compliance evaluation metric."""

import re

from evalforge.metrics.base import MetricResult


def instruction_compliance_score(
    response: str,
    required_items: list[str],
) -> MetricResult:
    """Measure the proportion of required phrases present in a response."""

    if not required_items:
        raise ValueError("required_items must contain at least one item.")

    normalized_response = re.sub(r"\s+", " ", response.casefold()).strip()

    matched = [
        item
        for item in required_items
        if re.sub(r"\s+", " ", item.casefold()).strip()
        in normalized_response
    ]

    missing = [
        item for item in required_items if item not in matched
    ]

    score = len(matched) / len(required_items)

    return MetricResult(
        name="instruction_compliance",
        score=score,
        details={
            "total_requirements": len(required_items),
            "matched_requirements": len(matched),
            "missing_requirements": missing,
        },
    )
