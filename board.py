"""
Sam Mynott
A00542458

Board module containing all functions related to the board.
"""

import random

from character import print_status
from colours import ansi_colours


def make_board(rows: int, columns: int) -> dict:
    """
    Create a 2D game board that is rows X columns where each coordinate contains a room description.

    :param rows: a positive, non-zero integer
    :param columns: a positive, non-zero integer
    :precondition: rows and columns must be positive and non-zero integers
    :postcondition: pair each coordinate with a random room description from room_descriptions, add row and column
                    amounts to board
    :raises ValueError: if rows is not a positive, non-zero integer
    :raises ValueError: if columns is not a positive, non-zero integer
    :return: a dictionary with a key 'Row' set to rows, a key 'Columns' set to columns, and all other keys are tuples
             with the board coordinate and the corresponding value is the room description as a string

    >>> gameboard = make_board(2, 2)
    >>> type(gameboard[(0, 0)]), type(gameboard["Rows"]), type(gameboard["Columns"])
    (<class 'str'>, <class 'int'>, <class 'int'>)
    >>> len(gameboard)
    6
    """
    board = {}
    room_descriptions = [
        "You're in a small underground parking garage.",
        "This room is full of well-cared for houseplants.",
        "You're in a lush forested room. The air smells delicious.",
        "A cool breeze wafts through an open window on your right.",
        "You find yourself in a convenience store.",
        "You're in an empty classroom.",
        "You're standing in a very quiet library. The room is tiny, but the ceiling is at least a few stories high.",
        "You're in a display bedroom at a furniture store. The bed looks really comfortable.",
        "A shag-carpeted conversation pit occupies the centre of this dimly lit living room.",
        "You're inside a humid greenhouse full of exotic tropical plants."]

    if type(rows) is not int or rows <= 0:
        raise ValueError("Rows must be a positive, non-zero integer.")

    if type(columns) is not int or columns <= 0:
        raise ValueError("Columns must be a positive, non-zero integer.")

    board["Rows"] = rows
    board["Columns"] = columns
    board["Level 1 Border"] = False
    board["Level 2 Border"] = False

    for row in range(rows):
        for col in range(columns):
            board[(row, col)] = random.choice(room_descriptions)

    return board


def print_board(board: dict, character: dict):
    """
    Print the board to the screen.

    :param board:
    :param character:
    :raises ValueError: if character is missing key 'X-coordinate' or 'Y-coordinate'
    :raises ValueError: if board is missing key 'Rows'
    :raises ValueError: if board is missing key 'Columns'
    :return:
    """
    colours = ansi_colours()
    non_coordinates = ["Rows", "Columns", "Level 1 Border", "Level 2 Border"]
    status_line = print_status(character)

    try:
        character_position = character["X-coordinate"], character["Y-coordinate"]
    except KeyError:
        raise ValueError("Parameter character is missing key 'X-coordinate' or 'Y-coordinate'.")

    try:
        board["Rows"]
    except KeyError:
        raise ValueError("Parameter board is missing key 'Rows'.")

    try:
        columns = board["Columns"]
    except KeyError:
        raise ValueError("Parameter board is missing key 'Columns'.")

    try:
        character_level = character["Level"]
    except KeyError:
        raise ValueError("Parameter character is missing key 'Level'.")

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
    the board.

    :param board: a dictionary where each key is a tuple with two integer coordinates and each value is the room
                  description as a string
    :param character: a dictionary with keys 'X-coordinate' and 'Y-coordinate' set to integers that when combined into a
                      tuple represent a location that exists in board
    :param direction: a string containing a cardinal direction in title case
    :precondition: board must be a dictionary where each key is a tuple with two integer coordinates and each value is
                   the room description as a string
    :precondition: character must be a dictionary with keys 'X-coordinate' and 'Y-coordinate' set to integers that when
                   combined into a tuple represent a location that exists in board
    :precondition: direction must be a string containing a cardinal direction in title case
    :postcondition: determine whether the character can move in the requested direction on the board
    :return: whether the character can move in the requested direction on the board, as a boolean

    >>> gameboard = {(0, 0): "Room A", (0, 1): "Room B", (1, 0): "Room C", (1, 1): "Room D"}
    >>> player = {"X-coordinate": 0, "Y-coordinate": 0}
    >>> move = "South"
    >>> validate_move(gameboard, player, move)
    True

    >>> move = "North"
    >>> validate_move(gameboard, player, move)
    False
    """
    character_level = character["Level"]
    x_coordinate = character["X-coordinate"]
    y_coordinate = character["Y-coordinate"]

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


def check_if_goal_attained(rows: int, columns: int, character: dict) -> bool:
    """
    Check if the character has reached the bottom right of the board.

    :param rows: a positive, non-zero integer
    :param columns: a positive, non-zero integer
    :param character: a dictionary with keys 'X-coordinate' and 'Y-coordinate' set to integers that when combined into a
                      tuple represent a location that exists in board
    :precondition: rows and columns must be positive and non-zero integers
    :precondition: character must be a dictionary with keys 'X-coordinate' and 'Y-coordinate' set to integers that when
                   combined into a tuple represent a location that exists in board
    :postcondition: check whether the character has reached the bottom right corner of the board
    :return: whether the character has reached the bottom right corner of the board, as a boolean

    >>> board_rows = 5
    >>> board_columns = 5
    >>> player = {"X-coordinate": 3, "Y-coordinate": 4}
    >>> check_if_goal_attained(board_rows, board_columns, player)
    False

    >>> player = {"X-coordinate": 4, "Y-coordinate": 4}
    >>> check_if_goal_attained(board_rows, board_columns, player)
    True
    """
    return (character["X-coordinate"], character["Y-coordinate"]) == (rows - 1, columns - 1)