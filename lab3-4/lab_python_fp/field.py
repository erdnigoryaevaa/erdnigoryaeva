"""Извлечение выбранных полей без значений None."""


def field(items, *keys):
    if not keys:
        raise ValueError("Укажите хотя бы один ключ")
    for item in items:
        if len(keys) == 1:
            value = item.get(keys[0])
            if value is not None:
                yield value
        else:
            selected = {key: item[key] for key in keys if item.get(key) is not None}
            if selected:
                yield selected


if __name__ == "__main__":
    people = [
        {"role": "Школьник", "age": 15, "salary": None},
        {"role": "Студент", "age": 19, "salary": None},
        {"role": "Работающий", "age": 35, "salary": 70000},
    ]
    print(list(field(people, "salary")))
    print(list(field(people, "role", "salary")))
