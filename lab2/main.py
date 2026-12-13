import colorama
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square


def main():
    colorama.init(autoreset=True)
    N = 4
    r = Rectangle("синего", N, N)
    c = Circle("зелёного", N)
    s = Square("красного", N)
    print(colorama.Fore.BLUE + repr(r))
    print(colorama.Fore.GREEN + repr(c))
    print(colorama.Fore.RED + repr(s))


if __name__ == "__main__":
    main()
