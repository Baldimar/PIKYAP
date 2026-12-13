from operator import itemgetter


class House:
    def __init__(self, id, name, area, street_id):
        self.id = id
        self.name = name
        self.area = area
        self.street_id = street_id


class Street:
    def __init__(self, id, name):
        self.id = id
        self.name = name


class HouseStreet:
    def __init__(self, street_id, house_id):
        self.street_id = street_id
        self.house_id = house_id


streets = [
    Street(1, 'Лесная улица'),
    Street(2, 'Мирный переулок'),
    Street(3, 'улица Садовая'),
]

houses = [
    House(1, 'Астра', 120.25, 1),
    House(2, 'Берёза', 156.5, 1),
    House(3, 'Атлас', 95, 2),
    House(4, 'Сосна', 130, 3),
]

links = [
    HouseStreet(1, 1), HouseStreet(1, 2),
    HouseStreet(2, 3), HouseStreet(3, 4),
    HouseStreet(3, 1),
]


def main():
    one_to_many = [(h.name, h.area, s.name)
                   for s in streets for h in houses
                   if h.street_id == s.id]

    many_to_many = [(h.name, s.name)
                    for s in streets for link in links
                    if s.id == link.street_id
                    for h in houses if h.id == link.house_id]

    print('Задание Е1')
    res_11 = {s.name: [h for h, _, st in one_to_many if st == s.name]
              for s in streets if 'улица' in s.name.lower().split()}
    print(res_11)

    print('\nЗадание Е2')
    averages = []
    for s in streets:
        areas = [a for _, a, st in one_to_many if st == s.name]
        if areas:
            averages.append((s.name, round(sum(areas) / len(areas), 2)))
    res_12 = sorted(averages, key=itemgetter(1))
    for street, area in res_12:
        print(f'{street}: {area:.2f} м²')

    print('\nЗадание Е3')
    res_13 = {h.name: [st for name, st in many_to_many if name == h.name]
              for h in houses if h.name.startswith('А')}
    print(res_13)


if __name__ == '__main__':
    main()
