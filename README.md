# Microwave Simulation

#### Video Demo: URL will be added after recording

#### Description:

Microwave Simulation is a Python console application created as a CS50P final
project. It presents a short, text-based demonstration of preparing food in a
microwave: the user opens the door, selects a food and one of its available
cooking modes, places the food inside, watches a countdown, and removes the
finished item. Door and food movement are shown with changing text frames in
the terminal. This is an educational simulation only. It does not connect to
electrical equipment, control a real appliance, or provide instructions for
real food preparation.

## Running the application

Python 3 is required. Open a terminal in the project’s root directory and run:

```text
python project.py
```

On some systems, the Python command is `python3` instead. When the main menu
appears, enter `1` to begin a cooking demonstration or `0` to exit. Choose a
food and then one of the modes listed for it by entering the corresponding
number. Invalid input is reported, and the program returns to the appropriate
menu. After a demonstration finishes, the main menu appears again.

The available foods are soup and pilaf, each with a heating mode; pizza, with
heating or baking; hot dog and shawarma, with heating or frying; steak, with
defrosting or frying; and chicken, with defrosting, frying, or baking. The
food-to-mode catalog is defined in one place, so the menu and the selection
logic use the same data.

## Project files

`project.py` is the application entry point and contains the required `main()`
function. It coordinates the menus, user input, food preparation sequence, and
terminal animation. The top-level helper `get_available_modes()` looks up the
modes for a food, `select_option()` validates a numbered menu choice, and
`create_food()` builds the selected food object. Keeping these operations in
separate functions makes the input and object-creation logic straightforward
to test independently. The functions `draw_microwave()`,
`open_microwave_door()`, `close_microwave_door()`, and
`animate_food_transfer()` render the door and food movement. After the
demonstration countdown, the application calls the microwave’s heating method
and removes the food from the appliance model.

`entities.py` defines the application’s domain classes. `Food` stores a name,
quantity, and temperature. `Socket` represents a hypothetical socket’s model
and voltage. `Microwave` stores its model, cooking mode, capacity, and the
food items inside it. Its `put_to_microwave()` method adds an item only when
capacity allows it. Its `heat()` method sets the temperature of the food
inside to 200 degrees. Its `freeze()` method caps overheated food at 200
degrees and reports the amount by which it exceeded that value. These classes
are a simple software model; they are not interfaces to physical devices.

`test_project.py` contains pytest tests in the project root, as required by
the assignment. Tests cover the three helper functions in `project.py`,
including valid and invalid selections, as well as microwave capacity,
heating, and overheating behavior. The tests do not run the timed animation.
`pytest.ini` configures pytest to discover root-level files named `test_*.py`.
`requirements.txt` lists pytest, which is needed for running the tests; the
application itself uses only Python’s standard library. `entities.txt` is an
empty, unused placeholder and is not needed to run or test the project.
`README.md` is the project’s main documentation, including setup, usage, file
descriptions, design choices, and submission reminders.

## Installing dependencies and running tests

If pytest is not installed, install the project’s listed dependency and run
the test suite with:

```text
python -m pip install -r requirements.txt
python -m pytest
```

The test suite can also be run directly with `python test_project.py`. Both
`python -m pytest` and the direct test-file command have been verified in the
project environment.

## Design choices and limitations

The project uses a terminal interface rather than a graphical framework. This
keeps setup simple, avoids additional runtime dependencies, and focuses the
implementation on Python functions, objects, and input validation. The food
catalog is centralized in `project.py`, while reusable food and appliance
behavior is kept in `entities.py`; this separation makes the main interaction
easier to follow and the core behavior easier to test. The countdown and
temperatures are illustrative values, not real cooking calculations. The
program does not model actual food safety, electrical behavior, appliance
controls, or the physical characteristics of food.

Before submitting, record a video no longer than three minutes and replace the
placeholder in the Video Demo line above with its accessible URL. At the
beginning of the video, show the project title, your name, GitHub and edX
usernames, city and country, and the recording date; then demonstrate the
application. Submit this README together with `project.py` and
`test_project.py` from the project directory. The video link and personal
details are left for the author to supply because they cannot be filled in
accurately without that information and a completed recording.
