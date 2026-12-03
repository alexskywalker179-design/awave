from entities import Food, Microwave, Socket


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
    test_put_to_microwave_success()
    test_put_to_microwave_failure()
    test_put_to_microwave_rejects_food_when_full()
    test_heat()
    test_entity_defaults_are_not_tuples()
