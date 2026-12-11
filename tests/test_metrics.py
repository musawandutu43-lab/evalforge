import pytest

from evalforge.metrics import (
    instruction_compliance_score,
    response_consistency_score,
)


def test_instruction_compliance_full_score():
    result = instruction_compliance_score(
        response="Python is useful for data analysis and automation.",
        required_items=["Python", "data analysis", "automation"],
    )

    assert result.score == 1.0
    assert result.details["matched_requirements"] == 3
    assert result.details["missing_requirements"] == []


def test_instruction_compliance_partial_score():
    result = instruction_compliance_score(
        response="Python is useful for data analysis.",
        required_items=["Python", "data analysis", "automation", "testing"],
    )

    assert result.score == 0.5
    assert result.details["matched_requirements"] == 2
    assert result.details["missing_requirements"] == [
        "automation",
        "testing",
    ]


def test_instruction_compliance_case_insensitive():
    result = instruction_compliance_score(
        response="PYTHON supports AUTOMATION.",
        required_items=["python", "automation"],
    )

    assert result.score == 1.0


def test_instruction_compliance_rejects_empty_requirements():
    with pytest.raises(ValueError):
        instruction_compliance_score("Some response", [])


def test_response_consistency_identical_responses():
    result = response_consistency_score(
        [
            "Python is useful for data analysis.",
            "Python is useful for data analysis.",
        ]
    )

    assert result.score == 1.0
    assert result.details["comparisons"] == 1


def test_response_consistency_partial_similarity():
    result = response_consistency_score(
        [
            "Python supports data analysis.",
            "Python supports software development.",
        ]
    )

    assert result.score == pytest.approx(1/3)


def test_response_consistency_rejects_single_response():
    with pytest.raises(ValueError):
        response_consistency_score(["Only one response"])


def test_response_consistency_handles_empty_responses():
    result = response_consistency_score(["", ""])

    assert result.score == 1.0
