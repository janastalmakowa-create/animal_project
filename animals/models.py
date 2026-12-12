# базовый класс животных
class Animal:
    def __init__(self, name, habitat):
        self.__name = name
        self.__habitat = habitat

    def get_name(self):
        return self.__name

    def get_habitat(self):
        return self.__habitat


# млекопитающее
class Mammal(Animal):
    def __init__(self, name, habitat, fur_color):
        super().__init__(name, habitat)
        self.__fur_color = fur_color

    def get_fur_color(self):
        return self.__fur_color


# птица
class Bird(Animal):
    def __init__(self, name, habitat, wing_span):
        super().__init__(name, habitat)
        self.__wing_span = wing_span

    def get_wing_span(self):
        return self.__wing_span


# списки животных
MAMMALS = [
    Mammal('Лев', 'Саванна', 'Золотистый'),
    Mammal('Слон', 'Лес', 'Серый'),
    Mammal('Волк', 'Тундра', 'Серый'),
]

BIRDS = [
    Bird('Орёл', 'Горы', 200),
    Bird('Попугай', 'Джунгли', 80),
    Bird('Пингвин', 'Антарктида', 100),
]


# базовый класс экспонатов
class Exhibit:
    def __init__(self, name, kind):
        self.name = name
        self.kind = kind


class Painting(Exhibit):
    def __init__(self, name, artist, year, style):
        super().__init__(name, 'Картина')
        self.artist = artist
        self.year = year
        self.style = style

    def details(self):
        return f'{self.artist}, {self.year}, {self.style}'


class Sculpture(Exhibit):
    def __init__(self, name, material, height):
        super().__init__(name, 'Скульптура')
        self.material = material
        self.height = height

    def details(self):
        return f'{self.material}, {self.height} см'


# отдельные списки экспонатов
PAINTINGS = [
    Painting('Летний сад', 'А. Соколов', 2010, 'Пейзаж'),
    Painting('У озера', 'М. Орлова', 2018, 'Реализм'),
    Painting('Зимний вечер', 'Е. Волкова', 2022, 'Импрессионизм'),
]

SCULPTURES = [
    Sculpture('Птица', 'Бронза', 45),
    Sculpture('Лошадь', 'Дерево', 70),
    Sculpture('Мечта', 'Мрамор', 120),
]
