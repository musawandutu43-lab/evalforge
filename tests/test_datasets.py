import json

import pytest

from evalforge.datasets import load_dataset


def test_load_valid_dataset(tmp_path):
    dataset_file = tmp_path / "dataset.json"
    dataset_file.write_text(
        json.dumps(
            [
                {
                    "id": "EF-001",
                    "prompt": "Explain Python.",
                    "required_items": ["automation", "analysis"],
                    "metadata": {"category": "technical"},
                }
            ]
        ),
        encoding="utf-8",
    )

    cases = load_dataset(dataset_file)

    assert len(cases) == 1
    assert cases[0].id == "EF-001"
    assert cases[0].prompt == "Explain Python."
    assert cases[0].required_items == ["automation", "analysis"]
    assert cases[0].metadata["category"] == "technical"


def test_reject_empty_dataset(tmp_path):
    dataset_file = tmp_path / "empty.json"
    dataset_file.write_text("[]", encoding="utf-8")

    with pytest.raises(ValueError, match="non-empty"):
        load_dataset(dataset_file)


def test_reject_duplicate_ids(tmp_path):
    dataset_file = tmp_path / "duplicate.json"
    records = [
        {"id": "EF-001", "prompt": "First", "required_items": ["one"]},
        {"id": "EF-001", "prompt": "Second", "required_items": ["two"]},
    ]
    dataset_file.write_text(json.dumps(records), encoding="utf-8")

    with pytest.raises(ValueError, match="Duplicate"):
        load_dataset(dataset_file)


def test_reject_missing_required_items(tmp_path):
    dataset_file = tmp_path / "invalid.json"
    records = [
        {"id": "EF-001", "prompt": "Explain Python.", "required_items": []}
    ]
    dataset_file.write_text(json.dumps(records), encoding="utf-8")

    with pytest.raises(ValueError, match="required_items"):
        load_dataset(dataset_file)
