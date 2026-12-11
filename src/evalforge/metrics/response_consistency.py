"""Response consistency evaluation metric."""

import re
from itertools import combinations

from evalforge.metrics.base import MetricResult


def response_consistency_score(
    responses: list[str],
) -> MetricResult:
    """Measure average lexical similarity across multiple responses."""

    if len(responses) < 2:
        raise ValueError("At least two responses are required.")

    token_sets = [
        set(re.findall(r"\b\w+\b", response.casefold()))
        for response in responses
    ]

    pair_scores = []

    for first, second in combinations(token_sets, 2):
        union = first | second
        intersection = first & second

        similarity = (
            len(intersection) / len(union)
            if union
            else 1.0
        )

        pair_scores.append(similarity)

    score = sum(pair_scores) / len(pair_scores)

    return MetricResult(
        name="response_consistency",
        score=score,
        details={
            "responses_compared": len(responses),
            "comparisons": len(pair_scores),
            "method": "Jaccard word-set similarity",
        },
    )
