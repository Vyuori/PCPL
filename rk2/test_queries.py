"""Три модульных теста Pytest: по одному для каждого запроса."""
from main import (
    Musician, Orchestra, OrchestraMusician,
    musicians, orchestras, memberships, query1, query2, query3,
)


def test_query1_surname_suffix():
    assert query1(musicians, orchestras) == [
        ("Иванов", "Академический оркестр"),
        ("Петров", "Академический оркестр"),
        ("Кузнецов", "Арктический оркестр"),
    ]
    assert query1([Musician(1, "ИВАНОВ", 10, 1)],
                  [Orchestra(1, "Оркестр")]) == [("ИВАНОВ", "Оркестр")]


def test_query2_average_and_sort():
    assert query2(musicians, orchestras) == [
        ("Камерный оркестр", 55000.0),
        ("Академический оркестр", 70000.0),
        ("Арктический оркестр", 70000.0),
    ]
    assert query2([], orchestras) == []


def test_query3_many_to_many():
    assert query3(musicians, orchestras, memberships) == {
        "Академический оркестр": ["Иванов", "Петров"],
        "Арктический оркестр": ["Иванов", "Кузнецов"],
    }
    # Один музыкант включён в два оркестра; пустая группа сохраняется.
    group = [Orchestra(1, "Альфа"), Orchestra(2, "Арка")]
    person = [Musician(1, "Иванов", 10, 1)]
    assert query3(person, group, [OrchestraMusician(1, 1)]) == {
        "Альфа": ["Иванов"], "Арка": [],
    }
