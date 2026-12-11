import time
from entities import Food, Microwave


FOOD_MODES = {
    "Суп": ["Подогрев"],
    "Плов": ["Подогрев"],
    "Пицца": ["Подогрев", "Выпечка"],
    "Хот-дог": ["Подогрев", "Жарка"],
    "Шаурма": ["Подогрев", "Жарка"],
    "Стейк": ["Разморозка", "Жарка"],
    "Курица": ["Разморозка", "Жарка", "Выпечка"],
}


def get_available_modes(food_name):
    """Return the cooking modes for a known food, or an empty list."""
    return FOOD_MODES.get(food_name, [])


def select_option(choice, options):
    """Return the selected option by its one-based menu number."""
    if not choice.isdigit():
        return None

    index = int(choice) - 1
    if 0 <= index < len(options):
        return options[index]
    return None


def create_food(food_name):
    """Create the food item used by the cooking simulation."""
    if food_name not in FOOD_MODES:
        raise ValueError(f"Неизвестное блюдо: {food_name}")
    return Food(food_name, 2, 30)


def draw_microwave(frame, status):
    print("\033[H\033[J", end="")
    print("Добро пожаловать в симуляцию микроволновки!\n")
    print(frame)
    print(f"\n{status}")


def open_microwave_door():
    frames = [
        """
    +-----------------------------+
    | +---------------------+     |
    | |                     |     |
    | |                     |     |
    | +---------------------+     |
    +-----------------------------+
        """,
        """
    +-----------------------------+
    |  /-------------------+      |
    | /                    |      |
    |/_____________________|      |
    +-----------------------------+
        """,
        """
    +-----------------------------+
    | /|  +----------------+      |
    |/ |  |                |      |
    |__|  +----------------+      |
    +-----------------------------+
        """
    ]

    for frame in frames:
        draw_microwave(frame, "Дверца открывается...")
        time.sleep(0.3)

    draw_microwave(frames[-1], "Дверца открыта")


def close_microwave_door():
    frames = [
        """
    +-----------------------------+
    | +---------------------+     |
    | |                     |     |
    | |                     |     |
    | +---------------------+     |
    +-----------------------------+
        """,
        """
    +-----------------------------+
    |  /-------------------+      |
    | /                    |      |
    |/_____________________|      |
    +-----------------------------+
        """,
        """
    +-----------------------------+
    | /|  +----------------+      |
    |/ |  |                |      |
    |__|  +----------------+      |
    +-----------------------------+
        """
    ]

    for frame in reversed(frames):
        draw_microwave(frame, "Дверца закрывается...")
        time.sleep(0.3)


def animate_food_transfer(food, placing):
    food_marker = f"[{food}]"
    empty_marker = "[пусто]"
    if placing:
        frames = [
            (food_marker, empty_marker, "Подносим блюдо к микроволновке..."),
            (empty_marker, food_marker, "Ставим блюдо внутрь..."),
        ]
    else:
        frames = [
            (empty_marker, food_marker, "Берём готовое блюдо..."),
            (food_marker, empty_marker, "Блюдо вынуто из микроволновки"),
        ]

    for outside, inside, status in frames:
        frame = f"""
    +-----------------------------+
    |         ДВЕРЦА ОТКРЫТА      |
    |                             |
    | Снаружи: {outside}          |
    | Внутри:  {inside}           |
    +-----------------------------+
        """
        draw_microwave(frame, status)
        time.sleep(0.5)


def main():
    food = list(FOOD_MODES)

    while True:
        print("\n1. Открыть микроволновку")
        print("0. Выход")

        command = input("\nВыбери действие: ")

        if command == "0":
            break

        elif command == "1":
            open_microwave_door()

            
            print("\nВыбери блюдо:\n")

            for i, item in enumerate(food, 1):
                print(f"{i}. {item}")

            choice = input("\nТвой выбор: ")

            selected_food = select_option(choice, food)
            if selected_food is None:
                print("\nНеверный выбор!")
                time.sleep(1)
                close_microwave_door()
                continue

            available_modes = get_available_modes(selected_food)

            print(f"\nВыбрано блюдо: {selected_food}")
            print("\nВыбери режим приготовления:\n")

            for i, item in enumerate(available_modes, 1):
                print(f"{i}. {item}")

            choice = input("\nТвой выбор: ")

            selected_mode = select_option(choice, available_modes)
            if selected_mode is not None:
                selected_food_obj = create_food(selected_food)

                my_microwave = Microwave(
                    "LG", selected_mode, 7, []
                )

                animate_food_transfer(selected_food, placing=True)
                my_microwave.put_to_microwave(selected_food_obj)

                print(f"\nБлюдо: {selected_food}")
                print(f"Выбран режим: {selected_mode}")

                time.sleep(1)
                close_microwave_door()

                print(f"\nПриготовление: {selected_food}")

                for i in range(5, 0, -1):
                    print(f"Осталось: {i} сек.")
                    time.sleep(1)

                my_microwave.heat()
                print("\nПриготовление завершено!")
                open_microwave_door()
                animate_food_transfer(selected_food, placing=False)
                my_microwave.foods.remove(selected_food_obj)
                close_microwave_door()

            else:
                print("\nНеверный выбор!")
                time.sleep(1)
                close_microwave_door()

        else:
            print("Неизвестная команда!")


if __name__ == "__main__":
    main()
