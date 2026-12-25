Калькулятор статистики

Описание проекта

Калькулятор статистики — консольное приложение на Python для обработки и анализа наборов числовых данных.

Программа позволяет загружать данные из TXT и JSON-файлов, фильтровать выбросы, выполнять нормализацию и рассчитывать основные статистические показатели.

Возможности

* Загрузка данных из TXT и JSON-файлов.
* Расчёт среднего арифметического.
* Расчёт медианы.
* Расчёт дисперсии.
* Расчёт стандартного отклонения.
* Определение минимального и максимального значений.
* Расчёт размаха.
* Фильтрация выбросов.
* Фильтрация значений по заданному диапазону.
* Нормализация данных методами Min-Max и Z-score.
* Последовательная обработка данных с помощью конвейера.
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
├── data/
├── examples/
├── main.py
├── profiling.py
├── requirements.txt
├── README.md
└── .gitignore

Установка

Для работы проекта необходим Python.

Клонируйте репозиторий:

git clone <ссылка-на-репозиторий>

Перейдите в папку проекта:

cd statistics-calculator

Создайте виртуальное окружение:

py -m venv .venv

Активируйте его в Windows:

.\.venv\Scripts\Activate.ps1

Установите зависимости:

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

Поддерживаемые форматы

TXT

Каждое число записывается с новой строки.

JSON

Данные должны содержать список чисел в ключе values:

{
    "values": [12.5, 15.3, 14.8, 100.0]
}

Тестирование

Для запуска тестов используется pytest:

py -m pytest -v

Для проверки покрытия кода:

py -m coverage run -m pytest
py -m coverage report

Для создания HTML-отчёта:

py -m coverage html

Текущее покрытие кода тестами — 87%.

Профилирование

Для анализа производительности используется cProfile и timeit.

Запуск:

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

Автор

Varyaaaxvi
Антонова Варвара