Калькулятор статистики

Описание проекта

Калькулятор статистики — консольное приложение на Python для обработки и анализа наборов числовых данных.

Программа позволяет загружать данные из TXT- и JSON-файлов, фильтровать выбросы, выполнять нормализацию и рассчитывать основные статистические показатели.

Возможности

* Загрузка данных из TXT и JSON-файлов.
* Расчёт среднего арифметического и медианы.
* Расчёт дисперсии и стандартного отклонения.
* Определение минимального и максимального значений.
* Расчёт размаха.
* Фильтрация выбросов.
* Фильтрация значений по заданному диапазону.
* Нормализация данных методами Min-Max и Z-score.
* Последовательная обработка данных с помощью конвейера (pipeline).
* Журналирование событий и ошибок.
* Измерение производительности программы.

Структура проекта

statistics-calculator/
│
├── src/
│   └── statistics_calculator/
│       ├── analyzers/
│       ├── decorators/
│       ├── factories/
│       ├── pipeline/
│       └── logger.py
│
├── tests/
│   ├── test_dataset.py
│   ├── test_decorators.py
│   ├── test_factories.py
│   └── test_statistics.py
│
├── data/
│   ├── values.txt
│   └── values.json
│
├── main.py
├── profiling.py
├── requirements.txt
├── README.md
└── .gitignore

Установка и запуск

Для работы проекта необходим Python.

1. Клонирование репозитория

git clone <ссылка-на-репозиторий>

Перейдите в папку проекта:

cd statistics-calculator

2. Создание виртуального окружения

py -m venv .venv

3. Активация окружения в Windows

.\.venv\Scripts\Activate.ps1

4. Установка зависимостей

py -m pip install -r requirements.txt

Запуск программы

Для вывода статистики:

py main.py -i data/values.txt --mode stats

Для анализа данных с фильтрацией выбросов:

py main.py -i data/values.txt --mode analyze --outlier-threshold 50

Для полной обработки данных:

py main.py -i data/values.txt --mode process

Для подробного журналирования:

py main.py -i data/values.txt --mode stats --verbose

Для просмотра справки:

py main.py --help

Поддерживаемые форматы данных

TXT

Каждое число записывается с новой строки.

Пример:

12.5
15.3
14.8
100.0
13.9

JSON

Данные должны содержать список чисел в ключе values.

Пример:

{
    "values": [12.5, 15.3, 14.8, 100.0]
}

Тестирование

Для запуска автоматических тестов используется pytest:

py -m pytest -v

Для проверки покрытия кода тестами:

py -m coverage run -m pytest
py -m coverage report

Для создания HTML-отчёта:

py -m coverage html

Результаты тестирования:

* Пройдено тестов: 24.
* Покрытие кода тестами: 87%.

HTML-отчёт создаётся в папке htmlcov. Для просмотра в Windows:

start htmlcov/index.html

Профилирование

Для анализа производительности используются инструменты cProfile и timeit.

Запуск в Windows PowerShell:

$env:PYTHONPATH = "src"
py profiling.py

Используемые технологии

* Python
* pytest
* coverage
* logging
* argparse
* pathlib
* cProfile
* timeit
* Git

Автор

Антонова Варвара
GitHub: Varyaaaxvi