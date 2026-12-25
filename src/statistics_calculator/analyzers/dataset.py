"""Модуль для хранения и загрузки наборов числовых данных."""
import json
from pathlib import Path
class Dataset:
    """Класс для работы с набором числовых данных."""
    def __init__(self, values: list[float]) -> None:
        """Создаёт набор данных и проверяет его значения."""
        if not values:
            raise ValueError("Набор данных не должен быть пустым.")
        if any(not isinstance(value, (int, float)) for value in values):
            raise TypeError("Все значения должны быть числами.")
        self._values = tuple(float(value) for value in values)
    @classmethod
    def from_file(cls, path: str | Path) -> "Dataset":
        """Создаёт набор данных из TXT или JSON-файла."""
        file_path = Path(path)
        text = file_path.read_text(encoding="utf-8")
        if file_path.suffix.lower() == ".json":
            try:
                data = json.loads(text)
                if isinstance(data, dict):
                    data = data.get("values")
                if not isinstance(data, list):
                    raise ValueError(
                        "JSON должен содержать список чисел "
                        "или объект с ключом 'values'."
                    )
                return cls(data)
            except json.JSONDecodeError as error:
                raise ValueError(
                    "Некорректный формат JSON-файла."
                ) from error
        return cls.from_string(text)
    @classmethod
    def from_string(cls, text: str) -> "Dataset":
        """Создаёт набор данных из текстовой строки."""
        values = []
        for line_number, line in enumerate(text.splitlines(), start=1):
            line = line.strip()
            if not line:
                continue
            try:
                values.append(float(line))
            except ValueError as error:
                raise ValueError(
                    f"Некорректное число в строке {line_number}: {line}"
                ) from error
        return cls(values)
    def __len__(self) -> int:
        return len(self._values)
    def __str__(self) -> str:
        return f"Dataset: {len(self)} значений"
    def __call__(self) -> tuple[float, ...]:
        return self._values
    def __getitem__(self, index: int | slice) -> float | tuple[float, ...]:
        return self._values[index]
    def __iter__(self):
        return iter(self._values)