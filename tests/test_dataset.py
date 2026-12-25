"""Тесты для класса Dataset."""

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