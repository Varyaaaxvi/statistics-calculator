"""Модуль расчёта статистических показателей."""

from math import sqrt
from statistics import median

def calculate_mean(values: list[float]) -> float:
    """Вычисляет среднее арифметическое."""
    if not values:
        raise ValueError("Нельзя анализировать пустой набор.")

    return sum(values) / len(values)

def calculate_median(values: list[float]) -> float:
    """Вычисляет медиану."""
    if not values:
        raise ValueError("Нельзя анализировать пустой набор.")

    return float(median(values))

def calculate_variance(values: list[float]) -> float:
    """Вычисляет дисперсию генеральной совокупности."""
    if not values:
        raise ValueError("Нельзя анализировать пустой набор.")

    mean = calculate_mean(values)
    return sum((value - mean) ** 2 for value in values) / len(values)

def calculate_std_dev(values: list[float]) -> float:
    """Вычисляет стандартное отклонение."""
    return sqrt(calculate_variance(values))

def calculate_range(values: list[float]) -> float:
    """Вычисляет размах набора данных."""
    if not values:
        raise ValueError("Нельзя анализировать пустой набор.")

    return max(values) - min(values)

def calculate_statistics(values: list[float]) -> dict[str, float]:
    """Возвращает все основные статистические показатели."""
    if not values:
        raise ValueError("Нельзя анализировать пустой набор.")

    return {
        "mean": calculate_mean(values),
        "median": calculate_median(values),
        "variance": calculate_variance(values),
        "std_dev": calculate_std_dev(values),
        "minimum": min(values),
        "maximum": max(values),
        "range": calculate_range(values),
    }