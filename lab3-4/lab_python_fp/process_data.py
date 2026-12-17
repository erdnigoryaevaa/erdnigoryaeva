"""Задача 7, вариант P1. Обработка инженерных вакансий из JSON."""

import argparse
import json
from pathlib import Path
from random import randint

if __package__:
    from .cm_timer import cm_timer_1
    from .field import field
    from .print_result import print_result
    from .unique import Unique
else:
    from cm_timer import cm_timer_1
    from field import field
    from print_result import print_result
    from unique import Unique


DEFAULT_DATA_PATH = Path(__file__).with_name("data_light.json")


@print_result
def f1(rows):
    """Извлекает уникальные названия и сортирует их от Я до А."""
    return sorted(Unique(filter(None, map(str.strip, field(rows, "job-name")))), key=str.casefold, reverse=True)


@print_result
def f2(titles):
    """Оставляет вакансии, начинающиеся на «инженер»."""
    return list(filter(lambda title: title.casefold().startswith("инженер"), titles))


@print_result
def f3(titles):
    """Добавляет требование опыта SQL."""
    return list(map(lambda title: f"{title} с опытом SQL", titles))


@print_result
def f4(titles):
    """Присваивает каждой вакансии случайную зарплату для демонстрации."""
    salaries = (randint(80_000, 150_000) for _ in titles)
    return [f"{title} — {salary} руб." for title, salary in zip(titles, salaries)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=DEFAULT_DATA_PATH,
                        help="путь к JSON (по умолчанию data_light.json рядом со скриптом)")
    args = parser.parse_args()
    try:
        with args.path.open(encoding="utf-8-sig") as file:
            rows = json.load(file)
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        parser.error(f"не удалось прочитать {args.path}: {error}")

    with cm_timer_1():
        f4(f3(f2(f1(rows))))


if __name__ == "__main__":
    main()
