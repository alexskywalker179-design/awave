from entities import Microwave, Food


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

def test_heat():
    test_food = Food("Kebab", 3, 60)
    test_microwave = Microwave("LG", "Defrosting", 7, [test_food])

    test_microwave.heat()
    assert test_food.temperature == 200


if __name__ == "__main__":
    test_put_to_microwave_success()
    test_put_to_microwave_failure()
    test_heat()
