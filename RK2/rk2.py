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


def query_e1(streets, houses):
    return {s.name: [h.name for h in houses if h.street_id == s.id]
            for s in streets if 'улица' in s.name.lower().split()}


def query_e2(streets, houses):
    averages = []
    for s in streets:
        areas = [h.area for h in houses if h.street_id == s.id]
        if areas:
            averages.append((s.name, round(sum(areas) / len(areas), 2)))
    return sorted(averages, key=itemgetter(1))


def query_e3(streets, houses, links):
    return {
        h.name: [s.name for s in streets for link in links
                 if link.street_id == s.id and link.house_id == h.id]
        for h in houses if h.name.startswith('А')
    }


def main():
    print('Задание Е1')
    print(query_e1(streets, houses))

    print('\nЗадание Е2')
    for street, area in query_e2(streets, houses):
        print(f'{street}: {area:.2f} м²')

    print('\nЗадание Е3')
    print(query_e3(streets, houses, links))


if __name__ == '__main__':
    main()
