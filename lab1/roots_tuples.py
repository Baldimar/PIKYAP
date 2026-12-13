import sys
import math


def get_coef(index, prompt):
    value = sys.argv[index] if index < len(sys.argv) else None
    while True:
        if value is None:
            value = input(prompt)
        try:
            coef = float(value)
            if math.isfinite(coef):
                return coef
        except ValueError:
            pass
        print("Введите действительное число.")
        value = None


def get_roots(a, b, c):
    if a == 0:
        if b == 0:
            return ('All',) if c == 0 else ('NoRoots',)
        values = [-c / b]
    else:
        d = b ** 2 - 4 * a * c
        if d < 0:
            return ('NoRoots',)
        values = [(-b + math.sqrt(d)) / (2 * a),
                  (-b - math.sqrt(d)) / (2 * a)]
    roots = set()
    for t in values:
        if t >= 0:
            roots.update([math.sqrt(t), -math.sqrt(t)])
    return ('Roots', *sorted(roots)) if roots else ('NoRoots',)


def print_roots(roots_tuple):
    match roots_tuple:
        case ('All',):
            print("Любое действительное число")
        case ('NoRoots',):
            print("Нет действительных корней")
        case ('Roots', *roots):
            print("Корни:", *roots)


def main():
    a = get_coef(1, "A = ")
    b = get_coef(2, "B = ")
    c = get_coef(3, "C = ")
    print_roots(get_roots(a, b, c))


if __name__ == "__main__":
    main()
