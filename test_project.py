import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from entities import Food, Microwave, Socket
from project import create_food, get_available_modes, select_option


def test_get_available_modes():
    assert get_available_modes("Пицца") == ["Подогрев", "Выпечка"]
    assert get_available_modes("Неизвестное блюдо") == []


def test_select_option():
    assert select_option("2", ["Подогрев", "Выпечка"]) == "Выпечка"
    assert select_option("0", ["Подогрев"]) is None
    assert select_option("не число", ["Подогрев"]) is None


def test_create_food():
    food = create_food("Пицца")
    assert (food.name, food.quantity, food.temperature) == ("Пицца", 2, 30)


def test_create_food_rejects_unknown_name():
    with pytest.raises(ValueError):
        create_food("Неизвестное блюдо")


def test_put_to_microwave_success():
    test_food = Food("Kebab", 3, 60)
    test_microwave = Microwave("LG", "Defrosting", 7, [])

    assert test_microwave.put_to_microwave(test_food) == 1
    assert test_microwave.foods == [test_food]


def test_put_to_microwave_failure():
    test_food = Food("Kebab", 3, 60)
    test_microwave_fail = Microwave("LG", "Defrosting", 0, [])

    assert test_microwave_fail.put_to_microwave(test_food) == 0
    assert test_microwave_fail.foods == []


def test_put_to_microwave_rejects_food_when_full():
    existing_food = Food("Soup", 1, 21)
    rejected_food = Food("Kebab", 3, 60)
    test_microwave = Microwave("LG", "Heating", 1, [existing_food])

    assert test_microwave.put_to_microwave(rejected_food) == 0
    assert test_microwave.foods == [existing_food]


def test_heat():
    test_food = Food("Kebab", 3, 60)
    another_food = Food("Soup", 1, 21)
    outside_food = Food("Pizza", 2, 30)
    test_microwave = Microwave("LG", "Heating", 7, [test_food, another_food])

    test_microwave.heat()
    assert test_food.temperature == 200
    assert another_food.temperature == 200
    assert outside_food.temperature == 30


def test_freeze_caps_overheated_food():
    overheated_food = Food("Soup", 1, 250)
    test_microwave = Microwave("LG", "Heating", 7, [overheated_food])

    test_microwave.freeze()

    assert overheated_food.temperature == 200


def test_entity_defaults_are_not_tuples():
    assert Socket.model is None
    assert Socket.voltage == 0
    assert Food.name is None
    assert Food.quantity == 0
    assert Food.temperature == 21
    assert Microwave.model is None
    assert Microwave.capacity_limit == 10
    assert Microwave.mode is None


if __name__ == "__main__":
    raise SystemExit(pytest.main(["-v", __file__]))
