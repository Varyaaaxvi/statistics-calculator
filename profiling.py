"""Профилирование производительности калькулятора."""

import cProfile
import timeit

from statistics_calculator.analyzers.statistics import (
    calculate_mean,
    calculate_statistics,
)

def test_statistics() -> None:
    """Проверяет скорость расчёта статистики."""
    values = [12.5, 15.3, 14.8, 13.9, 14.2, 15.1, 13.5] * 1000
    calculate_statistics(values)

def test_mean() -> None:
    """Проверяет скорость расчёта среднего значения."""
    values = [12.5, 15.3, 14.8, 13.9, 14.2, 15.1, 13.5] * 1000
    calculate_mean(values)

def main() -> None:
    """Запускает измерение производительности."""
    print("Профилирование с помощью cProfile:")
    cProfile.run("test_statistics(); test_mean()")

    print("\nИзмерение времени с помощью timeit:")
    execution_time = timeit.timeit(
        test_statistics,
        number=100,
    )
    print(f"Время 100 запусков: {execution_time:.6f} секунд")
    mean_time = timeit.timeit(
    test_mean,
    number=100,
)
    print(f"Время расчёта среднего за 100 запусков: {mean_time:.6f} секунд")

if __name__ == "__main__":
    main()