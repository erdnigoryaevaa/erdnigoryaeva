"""U1: уникальные элементы в порядке первого появления."""


class Unique:
    def __init__(self, items, *, ignore_case=True):
        self._items = iter(items)
        self._ignore_case = ignore_case
        self._seen = set()
        self._unhashable = []

    def __iter__(self):
        return self

    def __next__(self):
        for item in self._items:
            key = item.casefold() if self._ignore_case and isinstance(item, str) else item
            try:
                if key in self._seen:
                    continue
                self._seen.add(key)
            except TypeError:
                if key in self._unhashable:
                    continue
                self._unhashable.append(key)
            return item
        raise StopIteration


if __name__ == "__main__":
    data = ["Студент", "студент", "Школьник", "ШКОЛЬНИК", 0, 0]
    print(list(Unique(data)))
    print(list(Unique(iter(data), ignore_case=False)))
