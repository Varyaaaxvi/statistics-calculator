"""Тесты для статистических функций."""

import pytest

from statistics_calculator.analyzers.statistics import (
    calculate_mean,
    calculate_median,
    calculate_variance,
    calculate_std_dev,
    calculate_range,
    calculate_statistics,
)

def test_mean():
    assert calculate_mean([2, 4, 6]) == 4

def test_median():
    assert calculate_median([1, 3, 5]) == 3

def test_variance():
    assert calculate_variance([2, 4, 6]) == pytest.approx(2.6666667)

def test_std_dev():
    assert calculate_std_dev([2, 4, 6]) == pytest.approx(1.632993)

def test_range():
    assert calculate_range([2, 4, 6]) == 4

def test_all_statistics():
    result = calculate_statistics([2, 4, 6])

    assert result["mean"] == 4
    assert result["median"] == 4
    assert result["minimum"] == 2
    assert result["maximum"] == 6

def test_mean_empty():
    with pytest.raises(ValueError):
        calculate_mean([])