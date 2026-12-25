"""Тесты для декораторов."""

from statistics_calculator.decorators.tools import (
    log_calls,
    count_calls,
    measure_time,
)

def test_count_calls():
    func = count_calls(lambda: 10)

    func()
    func()
    func()

    assert func.calls == 3

def test_log_calls():
    func = log_calls(lambda: 15)

    assert func() == 15

def test_measure_time():
    func = measure_time(lambda: 20)

    assert func() == 20