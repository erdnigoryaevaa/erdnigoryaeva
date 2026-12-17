import math
import sys


def read_coefficient(index, name):
    value = sys.argv[index] if len(sys.argv) > index else None
    while True:
        try:
            number = float(value if value is not None else input(f'{name} = '))
            if not math.isfinite(number):
                raise ValueError
            return number
        except ValueError:
            print('Ошибка: введите действительное число.')
            value = None


def show(d, roots):
    print('Дискриминант:', d if d is not None else 'не определяется')
    if roots is None:
        print('Любое действительное число является корнем.')
    elif not roots:
        print('Действительных корней нет.')
    else:
        print('Корни:', ', '.join(f'{x:.10g}' for x in roots))


def solve(a, b, c):
    if a == 0:
        if b == 0:
            return None, None if c == 0 else []
        d, values = None, [-c / b]
    else:
        d = b*b - 4*a*c
        if d < 0:
            values = []
        elif d == 0:
            values = [-b / (2*a)]
        else:
            values = [(-b-math.sqrt(d))/(2*a), (-b+math.sqrt(d))/(2*a)]
    roots = set()
    for t in values:
        if t >= 0:
            roots.add(math.sqrt(t))
            roots.add(-math.sqrt(t) if t > 0 else 0.0)
    return d, sorted(roots)


if __name__ == '__main__':
    a, b, c = [read_coefficient(i, n) for i, n in enumerate('ABC', 1)]
    show(*solve(a, b, c))
