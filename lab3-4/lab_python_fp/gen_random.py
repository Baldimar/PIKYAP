from random import randint


def gen_random(count, low, high):
    for _ in range(count):
        yield randint(low, high)


if __name__ == '__main__':
    print(*gen_random(5, 1, 3))
