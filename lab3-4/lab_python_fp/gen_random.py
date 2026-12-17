"""G1: случайные нечётные числа на закрытом интервале."""

from random import randrange


def gen_random(num_count, begin, end):
    if num_count < 0:
        raise ValueError("Количество не может быть отрицательным")
    first = begin if begin % 2 else begin + 1
    if num_count and first > end:
        raise ValueError("В диапазоне нет нечётных чисел")
    for _ in range(num_count):
        yield randrange(first, end + 1, 2)


if __name__ == "__main__":
    print(list(gen_random(10, -4, 7)))
