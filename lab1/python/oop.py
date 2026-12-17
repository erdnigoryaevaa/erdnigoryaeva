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


class Equation:
    def __init__(self, a, b, c):
        self.a, self.b, self.c = a, b, c

    def discriminant(self):
        return self.b**2 - 4*self.a*self.c if self.a != 0 else None

    def solve(self):
        a, b, c = self.a, self.b, self.c
        d = self.discriminant()
        if a == 0:
            if b == 0:
                return d, None if c == 0 else []
            values = [-c/b]
        elif d < 0:
            values = []
        elif d == 0:
            values = [-b/(2*a)]
        else:
            values = [(-b-math.sqrt(d))/(2*a), (-b+math.sqrt(d))/(2*a)]
        roots = set()
        for t in values:
            if t >= 0:
                roots.update((-math.sqrt(t), math.sqrt(t)) if t > 0 else (0.0,))
        return d, sorted(roots)


if __name__ == '__main__':
    equation = Equation(*(read_coefficient(i, n) for i, n in enumerate('ABC', 1)))
    show(*equation.solve())
