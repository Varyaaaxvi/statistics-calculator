"""Тесты класса Dataset."""

import pytest

from statistics_calculator.analyzers.dataset import Dataset

def test_dataset_creation():
    dataset = Dataset([1, 2, 3])
    assert len(dataset) == 3

def test_dataset_from_string():
    dataset = Dataset.from_string("1\n2\n3")
    assert dataset() == (1.0, 2.0, 3.0)

def test_dataset_from_string_with_empty_lines():
    dataset = Dataset.from_string("1\n\n2\n\n3")
    assert len(dataset) == 3

def test_dataset_getitem():
    dataset = Dataset([10, 20, 30])
    assert dataset[0] == 10.0

def test_dataset_empty():
    with pytest.raises(ValueError):
        Dataset([])

def test_dataset_invalid_value():
    with pytest.raises(ValueError):
        Dataset.from_string("abc")

def test_dataset_from_json_list(tmp_path):
    json_file = tmp_path / "values.json"
    json_file.write_text("[1, 2, 3]", encoding="utf-8")

    dataset = Dataset.from_file(json_file)

    assert dataset() == (1.0, 2.0, 3.0)

def test_dataset_from_json_object(tmp_path):
    json_file = tmp_path / "values.json"
    json_file.write_text(
        '{"values": [10, 20, 30]}',
        encoding="utf-8",
    )

    dataset = Dataset.from_file(json_file)

    assert dataset() == (10.0, 20.0, 30.0)

def test_dataset_from_invalid_json(tmp_path):
    json_file = tmp_path / "values.json"
    json_file.write_text("{invalid json}", encoding="utf-8")

    with pytest.raises(ValueError):
        Dataset.from_file(json_file)

def test_dataset_from_json_without_values(tmp_path):
    json_file = tmp_path / "values.json"
    json_file.write_text('{"numbers": [1, 2, 3]}', encoding="utf-8")

    with pytest.raises(ValueError):
        Dataset.from_file(json_file)