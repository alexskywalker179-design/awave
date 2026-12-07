# Microwave Project Description

## Описание на русском

### О проекте

Microwave - это учебный проект на Python, который показывает текстовую
симуляцию работы микроволновки. Программа отображает в терминале открытие и
закрытие дверцы, выбор блюда и режима, перемещение блюда и обратный отсчёт.
Это демонстрация, а не программа для управления настоящим устройством.

### Как пользоваться

Запустите приложение из папки проекта:

```text
python3 microwave_app.py
```

В главном меню введите `1`, чтобы начать демонстрацию, или `0`, чтобы выйти.
Затем выберите блюдо и один из доступных для него режимов. После анимации и
обратного отсчёта блюдо будет извлечено, а приложение вернётся в меню.

Доступные блюда: суп, плов, пицца, хот-дог, шаурма, стейк и курица. Доступные
режимы зависят от блюда: подогрев, жарка, разморозка или выпечка.

### Структура проекта

- `microwave_app.py` - основное приложение: меню, выбор блюда и режима,
  анимация дверцы и блюда.
- `entities.py` - классы предметной области:
  - `Food` хранит название блюда, количество и температуру.
  - `Microwave` хранит модель, режим, вместимость и список блюд. Метод
    `put_to_microwave()` добавляет блюдо, если есть свободное место, а
    `heat()` устанавливает температуру блюд внутри на 200.
  - `Socket` хранит модель и напряжение розетки.
- `microwave_prototype.py` - черновой прототип с заготовками; для обычного
  запуска демонстрации используется `microwave_app.py`.
- `test.py` - автоматические тесты классов и методов.
- `pytest.ini` - настройки обнаружения тестов pytest.

### Ограничения

- Программа не подключается к микроволновке или розетке и не управляет
  реальным устройством.
- Обратный отсчёт является демонстрационным: основной сценарий не вызывает
  метод `heat()`, поэтому температура блюда фактически не меняется.
- Проверка вместимости есть в `Microwave.put_to_microwave()`, но основной
  сценарий добавляет блюдо в список напрямую и эту проверку не использует.

### Тесты

Запустите тесты командой:

```text
python3 -m pytest
```

## English Description

### About the project

Microwave is an educational Python project that presents a text-based
simulation of a microwave oven. The terminal display shows the door opening
and closing, food and cooking-mode selection, food movement, and a countdown.
It is a demonstration, not software for controlling a real appliance.

### How to use it

Run the application from the project directory:

```text
python3 microwave_app.py
```

At the main menu, enter `1` to start the demonstration or `0` to exit. Then
select a food item and one of its available modes. After the animation and
countdown, the food is removed and the application returns to the menu.

Available food items are soup, pilaf, pizza, hot dog, shawarma, steak, and
chicken. Available modes depend on the selected item and include heating,
frying, defrosting, and baking.

### Project structure

- `microwave_app.py` - the main application: menu, food and mode selection,
  and door and food animations.
- `entities.py` - the domain classes:
  - `Food` stores a food item's name, quantity, and temperature.
  - `Microwave` stores the model, mode, capacity, and food list.
    `put_to_microwave()` adds food when there is room, while `heat()` sets the
    temperature of the food inside to 200.
  - `Socket` stores the socket model and voltage.
- `microwave_prototype.py` - a draft prototype with code sketches;
  `microwave_app.py` is used for the regular demonstration.
- `test.py` - automated tests for the classes and methods.
- `pytest.ini` - pytest test-discovery settings.

### Limitations

- The program does not connect to a microwave or electrical socket and cannot
  control a real appliance.
- The countdown is for demonstration purposes: the main scenario does not call
  `heat()`, so the food's temperature does not actually change.
- Capacity checking is implemented in `Microwave.put_to_microwave()`, but the
  main scenario adds food directly to the list without using that check.

### Tests

Run the tests with:

```text
python3 -m pytest
```
