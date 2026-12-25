"""Тесты для фабрик преобразования данных."""

from statistics_calculator.factories.transformers import (
    create_outlier_filter,
    create_normalizer,
    create_range_filter,
)
from statistics_calculator.pipeline.processor import create_pipeline

def test_outlier_filter():
    filter_func = create_outlier_filter(50)
    result = filter_func([12.5, 15.3, 100.0])

    assert 100.0 not in result
    assert len(result) == 2

def test_range_filter():
    filter_func = create_range_filter(10, 20)
    result = filter_func([5, 10, 15, 20, 25])

    assert result == [10, 15, 20]

def test_minmax_normalizer():
    normalize = create_normalizer("minmax")
    result = normalize([0, 5, 10])

    assert result == [0.0, 0.5, 1.0]

def test_pipeline():
    pipeline = create_pipeline([
        create_outlier_filter(50),
        create_normalizer("minmax"),
    ])

    result = pipeline([10, 15, 100])

    assert len(result) == 2
    assert min(result) == 0.0
    assert max(result) == 1.0
def test_outlier_filter_invalid_threshold():
    import pytest

    with pytest.raises(ValueError):
        create_outlier_filter(0)

def test_normalizer_invalid_method():
    import pytest

    with pytest.raises(ValueError):
        create_normalizer("unknown")

def test_range_filter_invalid_range():
    import pytest

    with pytest.raises(ValueError):
        create_range_filter(20, 10)

def test_normalizer_constant_values():
    normalize = create_normalizer("minmax")

    assert normalize([5, 5, 5]) == [0.0, 0.0, 0.0]