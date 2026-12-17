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


def expand(t):
    match t:
        case t if t < 0:
            return ()
        case 0:
            return (0.0,)
        case _:
            return (-math.sqrt(t), math.sqrt(t))


def solve(a, b, c):
    match (a, b, c):
        case (0, 0, 0):
            return None, None
        case (0, 0, _):
            return None, []
        case (0, _, _):
            d, values = None, (-c/b,)
        case _:
            d = b*b - 4*a*c
            match d:
                case d if d < 0:
                    values = ()
                case 0:
                    values = (-b/(2*a),)
                case _:
                    values = ((-b-math.sqrt(d))/(2*a), (-b+math.sqrt(d))/(2*a))
    return d, sorted(set(x for group in map(expand, values) for x in group))


if __name__ == '__main__':
    show(*solve(*(read_coefficient(i, n) for i, n in enumerate('ABC', 1))))
