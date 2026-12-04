import time
from entities import Socket, Food, Microwave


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
    | Снаружи: {outside}
    | Внутри:  {inside}
    +-----------------------------+
        """
        draw_microwave(frame, status)
        time.sleep(0.5)


def main_loop():
    my_socket = Socket(model="VGH-30", voltage="220V")

    food = [
        "Суп",
        "Плов",
        "Пицца",
        "Хот-дог",
        "Шаурма",
        "Стейк",
        "Курица",
    ]

    # Режимы приготовления для каждого блюда
    modes = {
        "Суп": ["Подогрев"],
        "Плов": ["Подогрев"],
        "Пицца": ["Подогрев", "Выпечка"],
        "Хот-дог": ["Подогрев", "Жарка"],
        "Шаурма": ["Подогрев", "Жарка"],
        "Стейк": ["Разморозка", "Жарка"],
        "Курица": ["Разморозка", "Жарка", "Выпечка"],
    }

    while True:
        print("\n1. Открыть микроволновку")
        print("0. Выход")

        command = input("\nВыбери действие: ")

        if command == "0":
            break

        elif command == "1":
            open_microwave_door()

            # Выбор блюда
            print("\nВыбери блюдо:\n")

            for i, item in enumerate(food, 1):
                print(f"{i}. {item}")

            choice = input("\nТвой выбор: ")

            if not choice.isdigit() or not 1 <= int(choice) <= len(food):
                print("\nНеверный выбор!")
                time.sleep(1)
                close_microwave_door()
                continue

            selected_food = food[int(choice) - 1]

            # Получаем доступные режимы
            available_modes = modes[selected_food]

            print(f"\nВыбрано блюдо: {selected_food}")
            print("\nВыбери режим приготовления:\n")

            for i, item in enumerate(available_modes, 1):
                print(f"{i}. {item}")

            choice = input("\nТвой выбор: ")

            if choice.isdigit() and 1 <= int(choice) <= len(available_modes):

                selected_mode = available_modes[int(choice) - 1]

                # Создание выбранного продукта
                selected_food_obj = Food(selected_food, 2, 30)

                my_microwave = Microwave(
                    "LG", selected_mode, 7, []
                )

                animate_food_transfer(selected_food, placing=True)
                my_microwave.foods.append(selected_food_obj)

                print(f"\nБлюдо: {selected_food}")
                print(f"Выбран режим: {selected_mode}")

                time.sleep(1)
                close_microwave_door()

                print(f"\nПриготовление: {selected_food}")

                for i in range(5, 0, -1):
                    print(f"Осталось: {i} сек.")
                    time.sleep(1)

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
    main_loop()
