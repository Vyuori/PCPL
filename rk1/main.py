"""РК-1. Предметная область № 5, вариант Д."""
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


def main():
    # Связь 1:M: каждый музыкант имеет один основной оркестр.
    one_to_many = [
        (m.surname, m.salary, o.name)
        for o in orchestras for m in musicians if m.orchestra_id == o.id
    ]
    # Связь M:N: участие через таблицу связей.
    many_to_many = [
        (m.surname, o.name)
        for o in orchestras for link in memberships for m in musicians
        if link.orchestra_id == o.id and link.musician_id == m.id
    ]

    print("Д1. Музыканты с фамилией на «ов» и их оркестры")
    result1 = [(name, orchestra) for name, _, orchestra in one_to_many
               if name.casefold().endswith("ов")]
    pprint(result1, width=70, sort_dicts=False)

    print("\nД2. Средняя зарплата по оркестрам (по возрастанию)")
    averages = []
    for o in orchestras:
        salaries = [salary for _, salary, name in one_to_many
                    if name == o.name]
        if salaries:  # Для пустых оркестров среднее не определено.
            averages.append((o.name, sum(salaries) / len(salaries)))
    result2 = sorted(averages, key=itemgetter(1))
    pprint(result2, width=70, sort_dicts=False)

    print("\nД3. Оркестры на «А» и их музыканты (M:N)")
    result3 = {
        o.name: [name for name, orchestra in many_to_many
                 if orchestra == o.name]
        for o in orchestras if o.name.casefold().startswith("а")
    }
    pprint(result3, width=70, sort_dicts=False)


if __name__ == "__main__":
    main()
