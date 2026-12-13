import sys
import math


class SquareRoots:
    def get_coef(self, index, prompt):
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

    def get_coefs(self):
        self.a = self.get_coef(1, "A = ")
        self.b = self.get_coef(2, "B = ")
        self.c = self.get_coef(3, "C = ")

    def calculate_roots(self):
        a, b, c = self.a, self.b, self.c
        if a == 0:
            if b == 0:
                self.roots = None if c == 0 else []
                return
            values = [-c / b]
        else:
            d = b ** 2 - 4 * a * c
            if d < 0:
                self.roots = []
                return
            values = [(-b + math.sqrt(d)) / (2 * a),
                      (-b - math.sqrt(d)) / (2 * a)]
        roots = set()
        for t in values:
            if t >= 0:
                roots.update([math.sqrt(t), -math.sqrt(t)])
        self.roots = sorted(roots)

    def print_roots(self):
        if self.roots is None:
            print("Любое действительное число")
        elif self.roots:
            print("Корни:", *self.roots)
        else:
            print("Нет действительных корней")


def main():
    eq = SquareRoots()
    eq.get_coefs()
    eq.calculate_roots()
    eq.print_roots()


if __name__ == "__main__":
    main()
