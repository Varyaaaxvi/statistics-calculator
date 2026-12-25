"""Модуль последовательной обработки данных."""

from collections.abc import Callable

def create_pipeline(
    transforms: list[Callable[[list[float]], list[float]]]
):
    """Создаёт конвейер из нескольких преобразований."""

    def pipeline(values: list[float]) -> list[float]:
        result = values.copy()

        for transform in transforms:
            result = transform(result)

        return result

    return pipeline