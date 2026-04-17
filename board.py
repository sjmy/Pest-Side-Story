"""
Sam Mynott
A00542458

Board module containing all functions related to the board.
"""

import random
from collections.abc import Generator
from character import print_status
from colours import ansi_colours


def make_board(rows: int, columns: int, tile_descriptions: Generator[str]) -> dict:
    """
    Create a 2D game board that is rows X columns where each coordinate contains a room description.

    :param rows: a positive, non-zero integer
    :param columns: a positive, non-zero integer
    :param tile_descriptions: a generator where each yielded value is a string
    :precondition: rows and columns must be positive and non-zero integers
    :precondition: tile_descriptions must be a generator where each yielded value is a string
    :postcondition: create a dictionary where each board coordinate tuple is a key with the next yielded description
                    from tile_descriptions as its value, a 'Rows' and 'Columns' key with their respective parameters as
                    values, and a 'Level 1 Border' and 'Level 2 Border' key set to False
    :raises ValueError: if rows is not a positive, non-zero integer
    :raises ValueError: if columns is not a positive, non-zero integer
    :raises ValueError: if tile_descriptions is not a generator of strings
    :return: a dictionary with a key 'Row' set to rows, a key 'Columns' set to columns, keys 'Level 1 Border' and
             'Level 2 Border' key set to False and all other keys are tuples with the board coordinate and the
             corresponding value is the room description as a string
    """
    board = {}

    if type(rows) is not int or rows <= 0:
        raise ValueError("Parameter rows must be a positive, non-zero integer.")

    if type(columns) is not int or columns <= 0:
        raise ValueError("Parameter columns must be a positive, non-zero integer.")

    if type(tile_descriptions) is not Generator:
        raise ValueError("Parameter tile_descriptions must be a generator that yields strings.")

    board["Rows"] = rows
    board["Columns"] = columns
    board["Level 1 Border"] = False
    board["Level 2 Border"] = False

    for row in range(rows):
        for col in range(columns):
            board[(row, col)] = next(tile_descriptions)

    return board


def get_tile_descriptions() -> Generator[str]:
    """
    Build a generator of tile descriptions where each description has a randomly selected plant from the plants list.

    :postcondition: build a list of tile descriptions where each description has a randomly selected plant from the
                    plants list, shuffle the list, and build a generator loop that yields a description

    >>> test_descriptions = get_tile_descriptions()
    >>> type(next(test_descriptions))
    <class 'str'>
    """
    colours = ansi_colours()
    plants = ["cabbage plant", "sunflower", "nasturtium", "zinnia", "camellia", "dahlia", "young maple tree",
              "bean stalk", "beet plant", "bok choy", "broccoli bush", "chard", "cucumber", "kale", "lettuce plant",
              "stalk of okra", "rose bush", "spinach plant", "squash", "tomato plant"]
    tile_descriptions = [
        f"You stand on the ground beneath a {colours["bright_green"]}{random.choice(plants)}{colours["end"]}; it "
        f"towers far above your head.",
        f"You're at the foot of a {colours["bright_green"]}{random.choice(plants)}{colours["end"]}, their leaves "
        f"forming a dense forest at your level.",
        f"Underneath a giant {colours["bright_green"]}{random.choice(plants)}{colours["end"]}, you feel like you're in "
        f"a jungle.",
        f"You find yourself in the shadow of a {colours["bright_green"]}{random.choice(plants)}{colours["end"]}.",
        f"A giant drop of water drenches you from above. You look up to see the lovely {colours["bright_green"]}"
        f"{random.choice(plants)}{colours["end"]} you planted last year. Can't be too upset, I guess.",
        f"A giant {colours["bright_green"]}{random.choice(plants)}{colours["end"]} is before you.",
        f"You stand next to the massive {colours["bright_green"]}{random.choice(plants)}{colours["end"]} you planted a "
        f"few weeks ago. It smells delicious.",
        f"The fresh rain from last night glistens off the {colours["bright_green"]}{random.choice(plants)}"
        f"{colours["end"]}. The intoxicating scent of petrichor is everywhere.",
        f"It's a {colours["bright_green"]}{random.choice(plants)}{colours["end"]}! They look strange from this "
        f"perspective.",
        f"A massive {colours["bright_green"]}{random.choice(plants)}{colours["end"]} greets you.",
        f"You find yourself next to a beautiful {colours["bright_green"]}{random.choice(plants)}{colours["end"]} "
        f"towering above you.",
        f"\"I didn't put much thought into how I planted everything, did I?\" you think to yourself as you stand in "
        f"front of a {colours["bright_green"]}{random.choice(plants)}{colours["end"]}.",
        f"Your feet are muddy as you trudge along next to a massive {colours["bright_green"]}{random.choice(plants)}"
        f"{colours["end"]}.",
        f"You stumble into the mud next to the biggest {colours["bright_green"]}{random.choice(plants)}"
        f"{colours["end"]} you've ever seen.",
        f"It's a {colours["bright_green"]}{random.choice(plants)}{colours["end"]}! A very, very large one.",
        f"You stand in front of a super-sized {colours["bright_green"]}{random.choice(plants)}{colours["end"]}.",
        f"The heavenly scent of a fresh {colours["bright_green"]}{random.choice(plants)}{colours["end"]} fills the "
        f"air.",
        f"\"I should plant more of these.\" You stand in awe of a {colours["bright_green"]}{random.choice(plants)}"
        f"{colours["end"]} you planted this year for the first time.",
        f"It's a {colours["bright_green"]}{random.choice(plants)}{colours["end"]} you planted last summer. Just 1000 "
        f"times bigger than you've ever seen it.",
        f"A {colours["bright_green"]}{random.choice(plants)}{colours["end"]}! One of your favourites.",
        f"You stare up at a giant {colours["bright_green"]}{random.choice(plants)}{colours["end"]}. \"I should hike "
        f"more.\""]

    random.shuffle(tile_descriptions)
    while tile_descriptions:
        for description in tile_descriptions:
            yield description


def print_board_and_status(board: dict, character: dict):
    """
    Print the board and character status to the screen.

    Uses status_line as a generator to print the status in parallel with the board.

    :param board: a dictionary with keys 'Rows' and 'Columns' set to integers, 'Level 1 Border' and 'Level 2 Border' set
                  to boolean values
    :param character: a dictionary with keys 'X-coordinate', 'Y-coordinate', and 'Level' set to integers
    :raises ValueError: if character is missing key 'X-coordinate' or 'Y-coordinate'
    :raises ValueError: if character is missing key 'Level'
    :raises ValueError: if board is missing key 'Rows'
    :raises ValueError: if board is missing key 'Columns'
    :raises ValueError: if board is missing key 'Level 1 Border'
    :raises ValueError: if board is missing key 'Level 2 Border'
    :postcondition: print the board and character status to the screen
    """
    colours = ansi_colours()
    non_coordinates = ["Rows", "Columns", "Level 1 Border", "Level 2 Border"]
    status_line = print_status(character)

    try:
        character_position = character["X-coordinate"], character["Y-coordinate"]
    except KeyError:
        raise ValueError("Parameter character is missing key 'X-coordinate' or 'Y-coordinate'.")

    try:
        character_level = character["Level"]
    except KeyError:
        raise ValueError("Parameter character is missing key 'Level'.")

    try:
        board["Rows"]
    except KeyError:
        raise ValueError("Parameter board is missing key 'Rows'.")

    try:
        columns = board["Columns"]
    except KeyError:
        raise ValueError("Parameter board is missing key 'Columns'.")

    try:
        board["Level 1 Border"]
    except KeyError:
        raise ValueError("Parameter board is missing key 'Level 1 Border'.")

    try:
        board["Level 2 Border"]
    except KeyError:
        raise ValueError("Parameter board is missing key 'Level 2 Border'.")

    if character_level == 2:
        board["Level 1 Border"] = False
    if character_level == 3:
        board["Level 1 Border"] = False
        board["Level 2 Border"] = False

    print(f"\n{colours["white"]}+{colours["end"]}", end="")
    for square in range(columns):
        print(f"{colours["white"]}-{colours["end"]}", end="")
    print(f"{colours["white"]}+{colours["end"]}  ", end="")
    next(status_line)

    for key in board.keys():
        if key in non_coordinates:
            continue

        row, col = key[0], key[1]

        if col == 0:
            print(f"{colours["white"]}|{colours["end"]}", end="")

        if (row, col) == character_position:
            print(f"{colours["blue"]}{character["Name"][0]}{colours["end"]}", end="")
            if col == columns - 1:
                print("|  ", end="")
                try:
                    next(status_line)
                except StopIteration:
                    print()
            continue

        if row == 4 and board["Level 1 Border"] == True:
            print(f"{colours["red"]}2{colours["end"]}", end="")
        elif row == 7 and board["Level 2 Border"] == True:
            print(f"{colours["red"]}3{colours["end"]}", end="")
        else:
            print(" ", end="")

        if col == columns - 1:
            print(f"{colours["white"]}|  {colours["end"]}", end="")
            try:
                next(status_line)
            except StopIteration:
                print()

    print(f"{colours["white"]}+{colours["end"]}", end="")
    for square in range(columns):
        print(f"{colours["white"]}-{colours["end"]}", end="")
    print(f"{colours["white"]}+{colours["end"]}  ", end="")

    while True:
        try:
            next(status_line)
        except StopIteration:
            break
        else:
            for space in range(columns + 4):
                print(" ", end="")


def describe_current_location(board: dict, character: dict):
    """
    Use the character's X and Y coordinates to retrieve and print the description about that location on the board.

    :param board: a dictionary where each key is a tuple with two integer coordinates and each value is the room
                  description as a string
    :param character: a dictionary with keys 'X-coordinate' and 'Y-coordinate' set to integers that when combined into a
                      tuple represent a location that exists in board
    :precondition: board must be a dictionary where each key is a tuple with two integer coordinates and each value is
                   the room description as a string
    :precondition: character must be a dictionary with keys 'X-coordinate' and 'Y-coordinate' set to integers that when
                   combined into a tuple represent a location that exists in board
    :postcondition: the room description associated with the character's location will be printed
    :raises ValueError: if the coordinate does not exist on the board

    >>> gameboard = {(0, 0): "An empty room.", (0, 1): "A different empty room."}
    >>> player = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
    >>> describe_current_location(gameboard, player)
    An empty room.

    >>> player = {"X-coordinate": 0, "Y-coordinate": 1, "Current HP": 5}
    >>> describe_current_location(gameboard, player)
    A different empty room.
    """
    try:
        description = board[(character["X-coordinate"], character["Y-coordinate"])]
    except KeyError:
        raise ValueError("That coordinate does not exist on the board.")
    else:
        print(description)


def validate_move(board: dict, character: dict, direction: str) -> bool:
    """
    Determine where the player is on the board and whether they can travel in their desired direction without going off
    the board or into an area not suited for their level.

    Currently, the level borders are set to prevent Level 1 characters from moving beyond the fourth row, and Level 2
    characters from moving beyond the seventh row.

    :param board: a dictionary where each key is a tuple with two integer coordinates and each value is the room
                  description as a string, as well as keys 'Level 1 Border' and 'Level 2 Border' set to a boolean
    :param character: a dictionary with key 'Level' set to an integer, and keys 'X-coordinate' and 'Y-coordinate' set to
                      integers that when combined into a tuple represent a location that exists in board
    :param direction: a string containing a cardinal direction in title case
    :precondition: board must be a dictionary where each key is a tuple with two integer coordinates and each value is
                   the room description as a string, as well as keys 'Level 1 Border' and 'Level 2 Border' set to a
                   boolean
    :precondition: character must be a dictionary with key 'Level' set to an integer, and keys 'X-coordinate' and
                   'Y-coordinate' set to integers that when combined into a tuple represent a location that exists in
                   board
    :precondition: direction must be a string containing a cardinal direction in title case
    :postcondition: determine whether the character can move in the requested direction on the board
    :return: whether the character can move in the requested direction on the board, as a boolean

    >>> gameboard = {(0, 0): "Room A", (0, 1): "Room B", (1, 0): "Room C", (1, 1): "Room D", "Level 1 Border": False,
    ... "Level 2 Border": False}
    >>> player = {"Level": 1, "X-coordinate": 0, "Y-coordinate": 0}
    >>> move = "South"
    >>> validate_move(gameboard, player, move)
    True

    >>> move = "North"
    >>> validate_move(gameboard, player, move)
    False
    """
    try:
        character_level = character["Level"]
    except KeyError:
        raise ValueError("Parameter character is missing key 'Level'.")

    try:
        x_coordinate = character["X-coordinate"]
    except KeyError:
        raise ValueError("Parameter character is missing key 'X-coordinate'.")

    try:
        y_coordinate = character["Y-coordinate"]
    except KeyError:
        raise ValueError("Parameter character is missing key 'Y-coordinate'.")

    try:
        board["Level 1 Border"]
    except KeyError:
        raise ValueError("Parameter board is missing key 'Level 1 Border'.")

    try:
        board["Level 2 Border"]
    except KeyError:
        raise ValueError("Parameter board is missing key 'Level 2 Border'.")

    if direction == "North":
        user_location = (x_coordinate - 1, y_coordinate)
    elif direction == "South":
        user_location = (x_coordinate + 1, y_coordinate)
    elif direction == "East":
        user_location = (x_coordinate, y_coordinate + 1)
    elif direction == "West":
        user_location = (x_coordinate, y_coordinate - 1)
    else:
        return False

    if character_level == 1 and user_location[0] > 3:
        print("Your level is too low. ", end="")
        board["Level 1 Border"] = True
        return False

    if character_level == 2:
        board["Level 1 Border"] = False
        if user_location[0] > 6:
            print("Your level is too low. ", end="")
            board["Level 2 Border"] = True
            return False

    if character_level == 3:
        board["Level 1 Border"] = False
        board["Level 2 Border"] = False

    if user_location in board.keys():
        return True
    return False
