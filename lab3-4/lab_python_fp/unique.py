class Unique:
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get('ignore_case', False)
        self.seen = set()

    def __next__(self):
        while True:
            item = next(self.items)
            key = (item.lower() if self.ignore_case
                   and isinstance(item, str) else item)
            if key not in self.seen:
                self.seen.add(key)
                return item

    def __iter__(self):
        return self


if __name__ == '__main__':
    from gen_random import gen_random
    print(list(Unique([1] * 5 + [2] * 5)))
    print(list(Unique(gen_random(10, 1, 3))))
    data = list('aAbBaAbB')
    print(list(Unique(data)))
    print(list(Unique(data, ignore_case=True)))
