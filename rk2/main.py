"""РК-2. Рефакторинг РК-1. Предметная область № 5, вариант Д."""
from dataclasses import dataclass
from operator import itemgetter
from pprint import pprint


@dataclass(frozen=True)
class Musician:
    id: int
    surname: str
    salary: int
    orchestra_id: int


@dataclass(frozen=True)
class Orchestra:
    id: int
    name: str


@dataclass(frozen=True)
class OrchestraMusician:
    orchestra_id: int
    musician_id: int


# Вымышленные данные. orchestra_id задаёт основное место работы.
orchestras = [
    Orchestra(1, "Академический оркестр"),
    Orchestra(2, "Камерный оркестр"),
    Orchestra(3, "Арктический оркестр"),
    Orchestra(4, "Симфонический оркестр"),
]
musicians = [
    Musician(1, "Иванов", 60000, 1),
    Musician(2, "Петров", 80000, 1),
    Musician(3, "Смирнова", 50000, 2),
    Musician(4, "Кузнецов", 70000, 3),
    Musician(5, "Антонова", 60000, 2),
]
# Дополнительный список участия в разных оркестрах.
memberships = [
    OrchestraMusician(1, 1),
    OrchestraMusician(1, 2),
    OrchestraMusician(3, 1),
    OrchestraMusician(3, 4),
    OrchestraMusician(2, 3),
]


def join_one_to_many(people, groups):
    """Соединить записи по внешнему ключу orchestra_id."""
    return [(m.surname, m.salary, o.name)
            for o in groups for m in people if m.orchestra_id == o.id]


def join_many_to_many(people, groups, links):
    """Соединить записи через промежуточную таблицу."""
    return [(m.surname, o.name)
            for o in groups for link in links for m in people
            if link.orchestra_id == o.id and link.musician_id == m.id]


def query1(people, groups):
    """Д1: фамилии на «ов» и их основные оркестры."""
    return [(surname, orchestra)
            for surname, _, orchestra in join_one_to_many(people, groups)
            if surname.casefold().endswith("ов")]


def query2(people, groups):
    """Д2: средняя зарплата (пустые оркестры исключаются)."""
    averages = []
    for group in groups:
        salaries = [m.salary for m in people
                    if m.orchestra_id == group.id]
        if salaries:
            averages.append((group.name, sum(salaries) / len(salaries)))
    return sorted(averages, key=itemgetter(1))


def query3(people, groups, links):
    """Д3: оркестры на «А» и участники по связям M:N."""
    joined = join_many_to_many(people, groups, links)
    return {o.name: [surname for surname, name in joined if name == o.name]
            for o in groups if o.name.casefold().startswith("а")}


def main():
    print("Д1. Музыканты с фамилией на «ов» и их оркестры")
    pprint(query1(musicians, orchestras), width=70, sort_dicts=False)
    print("\nД2. Средняя зарплата по оркестрам (по возрастанию)")
    pprint(query2(musicians, orchestras), width=70, sort_dicts=False)
    print("\nД3. Оркестры на «А» и их музыканты (M:N)")
    pprint(query3(musicians, orchestras, memberships),
           width=70, sort_dicts=False)


if __name__ == "__main__":
    main()
