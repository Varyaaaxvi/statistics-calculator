"""Фабрики для преобразования наборов данных."""

def create_outlier_filter(threshold: float):
    """Создаёт фильтр для удаления выбросов."""

    if threshold <= 0:
        raise ValueError("Порог должен быть положительным.")

    def filter_outliers(values: list[float]) -> list[float]:
        if not values:
            return []

        middle = sorted(values)[len(values) // 2]

        if len(values) % 2 == 0:
            ordered = sorted(values)
            middle = (ordered[len(values) // 2 - 1] + middle) / 2

        return [
            value for value in values
            if abs(value - middle) <= threshold
        ]

    return filter_outliers
def create_normalizer(method: str):
    """Создаёт функцию нормализации данных."""

    if method not in ("minmax", "zscore"):
        raise ValueError("Метод должен быть minmax или zscore.")

    def normalize(values: list[float]) -> list[float]:
        if not values:
            return []

        if method == "minmax":
            minimum = min(values)
            maximum = max(values)

            if maximum == minimum:
                return [0.0 for _ in values]

            return [
                (value - minimum) / (maximum - minimum)
                for value in values
            ]

        mean = sum(values) / len(values)
        variance = sum((value - mean) ** 2 for value in values) / len(values)
        std_dev = variance ** 0.5

        if std_dev == 0:
            return [0.0 for _ in values]

        return [
            (value - mean) / std_dev
            for value in values
        ]

    return normalize
def create_range_filter(min_v: float, max_v: float):
    """Создаёт фильтр значений по заданному диапазону."""

    if min_v > max_v:
        raise ValueError("Минимум не может быть больше максимума.")

    def filter_range(values: list[float]) -> list[float]:
        return [
            value for value in values
            if min_v <= value <= max_v
        ]

    return filter_range