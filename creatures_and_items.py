"""
Sam Mynott
A00542458

Creatures and items module containing all functions related to creation and existence checks for creatures and items.
"""

import random
from collections.abc import Generator
from colours import ansi_colours


def there_are_aphids() -> bool:
    """
    Check for aphids.

    There is a 33% chance of encountering aphids.

    :postcondition: ensure that aphids are encountered 33% of the time
    :return: whether aphids have been encountered, as a boolean
    """
    return random.randint(1, 3) == 1


def there_are_ants() -> bool:
    """
    Check for ants.

    There is a 50% chance of encountering ants.

    :postcondition: ensure that ants are encountered 50% of the time
    :return: whether ants have been encountered, as a boolean
    """
    return random.randint(1, 2) == 1


def there_are_beneficial_insects() -> bool:
    """
    Check for beneficial insects.

    There is a 33% chance of encountering a beneficial insect.

    :postcondition: ensure that a beneficial insect is encountered 33% of the time
    :return: whether a beneficial insect has been encountered, as a boolean
    """
    return random.randint(1, 3) == 1


def there_are_items(character: dict) -> bool:
    """
    Check for items if the character has fewer than two items.

    There is a 66% chance of encountering an item.

    :param character: a dictionary with key 'Items' set to a list
    :postcondition: ensure that an item is encountered 66% of the time if the character has fewer than two items
    :return: whether an item has been encountered, as a boolean

    >>> test_character = {"Items": ["Garden Shears", "Diatomaceous Earth"]}
    >>> there_are_items(test_character)
    False
    """
    character_items = character["Items"]

    if len(character_items) > 1:
        return False

    result = random.randint(1, 3)

    if result == 1 or result == 2:
        return True
    return False


def make_aphid() -> dict:
    """
    Make an aphid.

    :postcondition: create a dictionary with key 'Name' set to 'Aphid', key 'HP' set to 1, key 'Max HP' set to 1, and
                    key 'Attack' set to 0
    :return: a dictionary with key 'Name' set to 'Aphid', key 'HP' set to 1, key 'Max HP' set to 1, and
             key 'Attack' set to 0

    >>> test_aphid = make_aphid()
    >>> test_aphid
    {'Name': 'Aphid', 'HP': 1, 'Max HP': 1, 'Attack': 0}
    """
    return {"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0}


def make_ant(character: dict) -> dict:
    """
    Make an ant based on the character's level.

    :param character: a dictionary with the key 'Level' set to an integer
    :precondition: character must be a dictionary with the key 'Level' set to an integer
    :postcondition: create ant with keys 'Name', 'HP', 'Max HP', and 'Attack' with values based on character level
    :return: a dictionary with key 'Name' set to a string, and 'HP', 'Max HP', and 'Attack' set to integers based on
             character level

    >>> test_character = {"Level": 1}
    >>> make_ant(test_character)
    {'Name': 'Farmer Ant', 'HP': 4, 'Max HP': 4, 'Attack': 2}

    >>> test_character["Level"] = 2
    >>> make_ant(test_character)
    {'Name': 'Soldier Ant', 'HP': 7, 'Max HP': 7, 'Attack': 3}
    """
    ant = {"Name": "Farmer Ant", "HP": 4, "Max HP": 4, "Attack": 2}
    character_level = character["Level"]

    if character_level == 2:
        ant["Name"] = "Soldier Ant"
        ant["HP"] = 7
        ant["Max HP"] = 7
        ant["Attack"] = 3
    elif character_level > 2:
        ant["Name"] = "Queen's Guard Ant"
        ant["HP"] = 10
        ant["Max HP"] = 10
        ant["Attack"] = 5
    return ant


def make_insect(character: dict) -> dict:
    """
    Make an insect based on the character's level.

    :param character: a dictionary with the key 'Level' set to an integer
    :precondition: character must be a dictionary with the key 'Level' set to an integer
    :postcondition: create insect with keys 'Name', 'HP', and 'Attack' with values based on character level
    :return: a dictionary with key 'Name' set to a string, and 'HP' and 'Attack' both set to integers based on character
             level

    >>> test_character = {"Level": 1}
    >>> make_insect(test_character)
    {'Name': 'Ladybug', 'HP': 10, 'Max HP': 10, 'Attack': 2}

    >>> test_character["Level"] = 3
    >>> make_insect(test_character)
    {'Name': 'Dragonfly', 'HP': 20, 'Max HP': 20, 'Attack': 5}
    """
    insect = {"Name": "Ladybug", "HP": 10, "Max HP": 10, "Attack": 2}
    character_level = character["Level"]

    if character_level == 2:
        random_insect = random.randint(1, 2)
        if random_insect == 1:
            insect["Name"] = "Hoverfly"
        if random_insect == 2:
            insect["Name"] = "Lacewing"
        insect["HP"] = 12
        insect["Max HP"] = 12
        insect["Attack"] = 4
    elif character_level > 2:
        insect["Name"] = "Dragonfly"
        insect["HP"] = 20
        insect["Max HP"] = 20
        insect["Attack"] = 5
    return insect


def make_ant_queen(rows: int, columns: int) -> dict:
    """
    Create the Ant Queen and set her coordinates to a random position in the last row of the board.

    :param rows: a positive, non-zero integer
    :param columns: a positive, non-zero integer
    :precondition: rows and columns must be a positive, non-zero integer
    :postcondition: create the Ant Queen dictionary with key 'Name' set to 'Ant Queen', 'HP' and 'Max HP' set to 25,
                    'Attack' set to 10, 'X-coordinate' set to the last row, and 'Y-coordinate' set to a random position
                    in the last row
    :return: a dictionary with key 'Name' set to 'Ant Queen', 'HP' and 'Max HP' set to 25, 'Attack' set to 10,
             'X-coordinate' set to the last row, and 'Y-coordinate' set to a random position in the last row

    >>> test_rows, test_columns = 10, 10
    >>> test_queen = make_ant_queen(test_rows, test_columns)
    >>> test_queen["X-coordinate"]
    9

    >>> 0 <= test_queen["Y-coordinate"] < test_columns
    True
    """
    row = rows - 1
    column = random.randint(0, columns - 1)
    return {"Name": "Ant Queen", "HP": 25, "Max HP": 25, "Attack": 10, "X-coordinate": row, "Y-coordinate": column}


def is_ant_queen_found(character: dict, ant_queen: dict) -> bool:
    """
    Check if the character has found the Ant Queen.

    :param ant_queen: a dictionary with keys 'X-coordinate' and 'Y-coordinate' set to integers that when combined into a
                      tuple represent a location that exists on the board
    :param character: a dictionary with keys 'X-coordinate' and 'Y-coordinate' set to integers that when combined into a
                      tuple represent a location that exists on the board
    :precondition: ant_queen and character must be a dictionary with keys 'X-coordinate' and 'Y-coordinate' set to
                   integers that when combined into a tuple represent a location that exists on the board
    :postcondition: check whether the character has found the Ant Queen
    :return: whether the character has found the Ant Queen, as a boolean

    >>> test_queen = {"X-coordinate": 9, "Y-coordinate": 8}
    >>> test_character = {"X-coordinate": 8, "Y-coordinate": 8}
    >>> is_ant_queen_found(test_character, test_queen)
    False

    >>> test_character["X-coordinate"] += 1
    >>> is_ant_queen_found(test_character, test_queen)
    True
    """
    return (character["X-coordinate"], character["Y-coordinate"]) == (ant_queen["X-coordinate"],
                                                                      ant_queen["Y-coordinate"])


def make_garden_shears() -> dict:
    """
    Create a garden shears item.

    :postcondition: create a dictionary with key 'Name' set to 'Garden Shears' and key 'Attack' set to 3
    :return: a dictionary with key 'Name' set to 'Garden Shears' and key 'Attack' set to 3

    >>> test_shears = make_garden_shears()
    >>> test_shears
    {'Name': 'Garden Shears', 'Attack': 3}
    """
    return {"Name": "Garden Shears", "Attack": 3}


def make_diatomaceous_earth() -> dict:
    """
    Create a diatomaceous earth item.

    :postcondition: create a dictionary with key 'Name' set to 'Diatomaceous Earth', key 'Attack' set to 4, key
                    'Remaining' set to 3, and key 'Throw' set to an instance of throw_diatomaceous_earth()
    :return: a dictionary with key 'Name' set to 'Diatomaceous Earth', key 'Attack' set to 4, key 'Remaining' set to 3,
             and key 'Throw' set to an instance of throw_diatomaceous_earth()

    >>> test_earth = make_diatomaceous_earth()
    >>> test_earth["Name"]
    'Diatomaceous Earth'

    >>> type(test_earth["Throw"])
    <class 'generator'>
    """
    throw = throw_diatomaceous_earth()
    return {"Name": "Diatomaceous Earth", "Attack": 4, "Remaining": 3, "Throw": throw}


def throw_diatomaceous_earth() -> Generator[int]:
    """
    Reduce the remaining uses of the diatomaceous earth object by 1.

    Uses a generator to yield the remaining uses of this instance of diatomaceous earth.

    :postcondition: set the uses to 3, and reduce uses by 1 and yield the remaining uses every time this function is
                    called

    >>> test_throw = throw_diatomaceous_earth()
    >>> next(test_throw)
    2

    >>> next(test_throw)
    1
    """
    uses = 3
    while uses > 0:
        uses -= 1
        yield uses


def get_item(character: dict):
    """
    Add Garden Shears or Diatomaceous Earth to the character's items.

    :param character: a dictionary with key 'Name' set to a string and key 'Items' set to a list
    :precondition: character must be a dictionary with key 'Items' set to a list
    :postcondition: add Garden Shears or Diatomaceous Earth to the character's items
    """
    colours = ansi_colours()
    character_items = character["Items"]
    character_item_names = [item["Name"] for item in character_items]

    print()
    if "Garden Shears" not in character_item_names:
        garden_shears = make_garden_shears()
        character["Items"].append(garden_shears)
        print(f"{colours["blue"]}{character["Name"]}{colours["end"]} has acquired "
              f"{colours["blue"]}{garden_shears["Name"]}{colours["end"]}!\nSomehow the "
              f"{colours["blue"]}{garden_shears["Name"]}{colours["end"]} are the perfect size for you.")
    elif "Diatomaceous Earth" not in character_item_names:
        diatomaceous_earth = make_diatomaceous_earth()
        character["Items"].append(diatomaceous_earth)
        print(f"{colours["blue"]}{character["Name"]}{colours["end"]} has acquired "
              f"{colours["blue"]}{diatomaceous_earth["Name"]}{colours["end"]}!\nThe fossilized remains of ancient algae"
              f" can be used to wear away the exoskeletons of {colours["red"]}Aphids{colours["end"]} and "
              f"{colours["red"]}Ants{colours["end"]}.\nLooks like there's enough for {colours["blue"]}three uses"
              f"{colours["end"]} here.")