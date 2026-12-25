"""Декораторы для дополнительных возможностей программы."""

from functools import wraps
import logging

def log_calls(func):
    """Записывает в журнал вызовы функций."""

    func
    def wrapper(*args, **kwargs):
        logging.info("Вызвана функция: %s", func.__name__)

        result = func(*args, **kwargs)

        logging.info("Функция %s завершила работу", func.__name__)

        return result

    return wrapper
def count_calls(func):
    """Подсчитывает количество вызовов функции."""

    func
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        logging.info(
            "Функция %s вызвана %s раз",
            func.__name__,
            wrapper.calls
        )

        return func(*args, **kwargs)

    wrapper.calls = 0

    return wrapper
from time import perf_counter

def measure_time(func):
    """Измеряет время выполнения функции."""

    func
    def wrapper(*args, **kwargs):
        start = perf_counter()

        result = func(*args, **kwargs)

        elapsed = perf_counter() - start

        logging.info(
            "Функция %s выполнилась за %.6f секунд",
            func.__name__,
            elapsed
        )

        return result

    return wrapper