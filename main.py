"""Главный модуль приложения."""
import argparse
import logging
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "src"))
from statistics_calculator.analyzers.dataset import Dataset
from statistics_calculator.analyzers.statistics import calculate_statistics
from statistics_calculator.factories.transformers import (
    create_outlier_filter,
    create_normalizer,
    create_range_filter,
)
from statistics_calculator.pipeline.processor import create_pipeline
from statistics_calculator.decorators.tools import (
    log_calls,
    count_calls,
    measure_time,
)
from statistics_calculator.logger import setup_logger
def create_parser() -> argparse.ArgumentParser:
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Калькулятор статистики числовых данных."
    )
    parser.add_argument(
        "-i",
        "--input",
        required=True,
        help="Путь к TXT или JSON-файлу с числовыми данными.",
    )
    parser.add_argument(
        "--mode",
        choices=["stats", "analyze", "process"],
        default="stats",
        help="Режим работы программы.",
    )
    parser.add_argument(
        "--outlier-threshold",
        type=float,
        default=50.0,
        help="Порог фильтрации выбросов.",
    )
    parser.add_argument(
        "--min-value",
        type=float,
        help="Минимальное допустимое значение.",
    )
    parser.add_argument(
        "--max-value",
        type=float,
        help="Максимальное допустимое значение.",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Подробный вывод информации.",
    )
    return parser
@measure_time
@log_calls
@count_calls
def main() -> None:
    """Запускает калькулятор статистики."""
    parser = create_parser()
    args = parser.parse_args()
    setup_logger(verbose=args.verbose)
    logging.info("Выбран режим работы: %s", args.mode)
    logging.debug("Запущена программа калькулятора статистики")
    if args.min_value is not None and args.max_value is not None:
        if args.min_value > args.max_value:
            parser.error(
                "Минимальное значение не может быть больше максимального."
            )
    try:
        dataset = Dataset.from_file(args.input)
        logging.info("Файл успешно загружен: %s", args.input)
        values = list(dataset)
        if args.mode == "analyze":
            process = create_pipeline([
                create_outlier_filter(args.outlier_threshold),
            ])
            values = process(values)
        elif args.mode == "process":
            transforms = [
                create_outlier_filter(args.outlier_threshold),
            ]
            if args.min_value is not None and args.max_value is not None:
                transforms.append(
                    create_range_filter(args.min_value, args.max_value)
                )
            transforms.append(create_normalizer("minmax"))
            process = create_pipeline(transforms)
            values = process(values)
        if not values:
            logging.warning("После обработки не осталось значений")
        print("\nРезультаты анализа:")
        print(f"Количество значений: {len(values)}")
        statistics = calculate_statistics(values)
        for name, value in statistics.items():
            print(f"{name}: {value:.4f}")
    except (ValueError, FileNotFoundError) as error:
        logging.error("Ошибка при работе программы: %s", error)
        print(f"Ошибка: {error}")
        raise SystemExit(1)
if __name__ == "__main__":
    main()