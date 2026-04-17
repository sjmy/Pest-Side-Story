"""
Sam Mynott
A00542458

Character module containing all functions related to the character.
"""

import random
from collections.abc import Generator
from colours import ansi_colours


def make_character(name: str) -> dict:
    """
    Create a new character with a name, starting location coordinates, level, HP, max HP, XP, attack, items,
    and beneficial insects.

    :param name: a string
    :precondition: name must be a string
    :postcondition: create a new character with a name starting location coordinates, level, HP, max HP, XP, attack,
                    items, and beneficial insects
    :return: a dictionary with a key 'Name' set to the name parameter, keys 'X-coordinate' and 'Y-coordinate' each set
             to 0, a key 'HP' set to 10, a key 'Max HP' set to 10, a key 'XP' set to 0, a key 'Attack' set to 1, a key
             'Items' set to an empty list, and a key 'Beneficial Insects' set to an empty list.

    >>> player = make_character("Monty")
    >>> player["X-coordinate"], player["Y-coordinate"]
    (0, 0)

    >>> player["Level"], player["HP"], player["Max HP"], player["XP"], player["Attack"]
    (1, 10, 10, 0, 1)

    >>> player["Name"], type(player["Items"]), type(player["Beneficial Insects"])
    ('Monty', <class 'list'>, <class 'list'>)
    """
    return {"Name": name, "X-coordinate": 0, "Y-coordinate": 0, "Level": 1, "HP": 10, "Max HP": 10,
            "XP": 0, "Attack": 1, "Items": [], "Beneficial Insects": []}


def print_status(character: dict) -> Generator:
    """
    Print character status one line at a time via a generator

    :param character: a dictionary with key 'Name', 'Level', 'HP', 'Max HP', 'XP', 'Items', and 'Beneficial Insects'
    :precondition: character must be a dictionary with key 'Name', 'Level', 'HP', 'Max HP', 'XP', 'Items', and
                   'Beneficial Insects'
    :postcondition: create a generator that prints status information one line at a time
    :raises ValueError: if character is missing key 'Name'
    :raises ValueError: if character is missing key 'Level'
    :raises ValueError: if character is missing key 'HP'
    :raises ValueError: if character is missing key 'Max HP'
    :raises ValueError: if character is missing key 'XP'
    :raises ValueError: if character is missing key 'Items'
    :raises ValueError: if character is missing key 'Beneficial Insects'
    :return: a generator that prints status information one line at a time
    """
    colours = ansi_colours()

    try:
        name = character["Name"]
    except KeyError:
        raise ValueError("Parameter character missing key 'Name'.")

    try:
        level = character["Level"]
    except KeyError:
        raise ValueError("Parameter character missing key 'Level'.")

    try:
        hp = character["HP"]
    except KeyError:
        raise ValueError("Parameter character missing key 'HP'.")

    try:
        max_hp = character["Max HP"]
    except KeyError:
        raise ValueError("Parameter character missing key 'Max HP'.")

    try:
        xp = character["XP"]
    except KeyError:
        raise ValueError("Parameter character missing key 'XP'.")

    try:
        items = character["Items"]
    except KeyError:
        raise ValueError("Parameter character missing key 'Items'.")

    try:
        insect_friends = character["Beneficial Insects"]
    except KeyError:
        raise ValueError("Parameter character missing key 'Beneficial Insects'.")

    print(f"{colours["bright_yellow"]}STATUS{colours["end"]}")
    yield
    print(f"{colours["bright_white"]}Name{colours["end"]}: {colours["blue"]}{name}{colours["end"]}")
    yield
    print(f"{colours["bright_white"]}Level{colours["end"]}: {colours["bright_cyan"]}{level}{colours["end"]}\t|\t"
          f"{colours["bright_white"]}HP{colours["end"]}: {colours["bright_green"]}{hp}{colours["end"]}/"
          f"{colours["bright_green"]}{max_hp}{colours["end"]}\t|\t{colours["bright_white"]}XP{colours["end"]}: "
          f"{colours["bright_magenta"]}{xp}{colours["end"]}", end=" ")

    if character["Level"] == 1:
        print(f"{colours["white"]}({colours["end"]}{colours["bright_magenta"]}{10 - xp}{colours["end"]} "
              f"{colours["white"]}XP to next level){colours["end"]}")
    elif character["Level"] == 2:
        print(f"{colours["white"]}({colours["end"]}{colours["bright_magenta"]}{25 - xp}{colours["end"]} "
              f"{colours["white"]}XP to next level){colours["end"]}")
    else:
        print(f"{colours["white"]}Max level!{colours["end"]}")

    yield
    print()
    yield

    if len(items) > 0:
        print(f"{colours["bright_yellow"]}ITEMS{colours["end"]}")
        yield
    for item in items:
        if item["Name"] == "Diatomaceous Earth":
            print(f"{colours["bright_white"]}{item["Name"]}{colours["end"]}\t|\t{colours["bright_white"]}Attack: "
                  f"{colours["end"]}{colours["bright_red"]}{item["Attack"]}{colours["end"]}\t|\t"
                  f"{colours["bright_white"]}Remaining uses{colours["end"]}: {colours["bright_cyan"]}"
                  f"{item["Remaining"]}{colours["end"]}")
        else:
            print(f"{colours["bright_white"]}{item["Name"]}{colours["end"]}\t\t\t|\t{colours["bright_white"]}Attack"
                  f"{colours["end"]}: {colours["bright_red"]}{item["Attack"]}{colours["end"]}")
        yield

    print()
    yield

    if len(insect_friends) > 0:
        print(f"{colours["bright_yellow"]}BENEFICIAL INSECT FRIENDS{colours["end"]}")
        yield
    for friend in insect_friends:
        print(f"{colours["bright_white"]}{friend["Name"]}{colours["end"]}\t|\t{colours["bright_white"]}HP"
              f"{colours["end"]}: {colours["bright_green"]}{friend["HP"]}{colours["end"]}/"
              f"{colours["bright_green"]}{friend["Max HP"]}{colours["end"]}\t|\t{colours["bright_white"]}Attack"
              f"{colours["end"]}: {colours["bright_red"]}{friend["Attack"]}{colours["end"]}")
        yield


def move_character(character: dict, direction: str):
    """
    Update the character's X or Y coordinate based on the direction.

    :param character: a dictionary with keys 'X-coordinate' and 'Y-coordinate' set to integers that when combined into a
                      tuple represent a location that exists in board
    :param direction: a string containing a cardinal direction in title case
    :precondition: character must be a dictionary with keys 'X-coordinate' and 'Y-coordinate' set to integers that when
                   combined into a tuple represent a location that exists in board
    :precondition: direction must be a string containing a cardinal direction in title case
    :postcondition: update the character's 'X-coordinate' or 'Y-coordinate' key based on the direction
    :raises ValueError: if direction is not 'North', 'South', 'East', or 'West'

    >>> player = {"X-coordinate": 0, "Y-coordinate": 0}
    >>> move = "South"
    >>> move_character(player, move)
    >>> player
    {'X-coordinate': 1, 'Y-coordinate': 0}

    >>> move = "East"
    >>> move_character(player, move)
    >>> player
    {'X-coordinate': 1, 'Y-coordinate': 1}
    """
    if direction == "North":
        character["X-coordinate"] -= 1
    elif direction == "South":
        character["X-coordinate"] += 1
    elif direction == "East":
        character["Y-coordinate"] += 1
    elif direction == "West":
        character["Y-coordinate"] -= 1
    else:
        raise ValueError("The direction parameter must be 'North', 'South', 'East', or 'West'.")


def character_has_levelled(character: dict) -> bool:
    """
    Check if the character has enough XP to level up.

    :param character: a dictionary containing the key 'XP' set to an integer
    :precondition: character must be a dictionary containing the key 'XP' set to an integer
    :postcondition: determine if the character has enough XP to level up
    :return: whether the character has enough experience to level up, as a boolean

    >>> player = {"Name": "Monty", "Level": 1, "XP": 9}
    >>> character_has_levelled(player)
    False

    >>> player["XP"] += 1
    >>> character_has_levelled(player)
    True
    """
    level_two_threshold = 10
    level_three_threshold = 25
    current_level = character["Level"]
    current_xp = character["XP"]

    if current_level == 1:
        if current_xp >= level_two_threshold:
            return True

    if current_level == 2:
        if current_xp >= level_three_threshold:
            return True
    return False


def level_up_character(character: dict):
    """
    Increase the character level by 1 and Max HP by 5, and set character HP to the character's new Max HP.

    :param character: a dictionary containing the keys 'Level', 'HP', and 'Max HP' set to an integer
    :precondition: character must be a dictionary containing the keys 'Level', 'HP', and 'Max HP' set to an integer
    :postcondition: increase character 'Level' by 1 and 'Max HP' by 5, and set 'HP' to the character's new 'Max HP'
    """
    colours = ansi_colours()
    character["Level"] += 1
    character["Max HP"] += 5
    character["HP"] = character["Max HP"]
    hp = character["HP"]
    max_hp = character["Max HP"]
    level = character["Level"]

    print(f"{colours["bright_white"]}\nLevel up!{colours["end"]} You are now {colours["bright_white"]}Level "
          f"{colours["end"]}{colours["bright_cyan"]}{level}{colours["end"]}!\nThe mysterious power of the garden gives "
          f"you extra strength! {colours["bright_white"]}HP{colours["end"]}: {colours["bright_green"]}{hp}"
          f"{colours["end"]}/{colours["bright_green"]}{max_hp}{colours["end"]}")


def choose_target(character: dict) -> dict:
    """
    Choose a random target between the character and any beneficial insects with the character.

    :param character: a dictionary with key 'Beneficial Insects' set to a list
    :precondition: character must be a dictionary with key 'Beneficial Insects' set to a list
    :postcondition: randomly select a target between the character and any beneficial insects with the character
    :return: a character or beneficial insect, as a dictionary
    """
    insects = character.get("Beneficial Insects", [])
    target_options = [insect for insect in insects]
    target_options.append(character)

    return random.choice(target_options)


def is_alive(character: dict) -> bool:
    """
    Check if character is still alive (HP is greater than 0).

    :param character: a dictionary with key 'HP' set to an integer
    :precondition: character must be a dictionary with key 'HP' set to an integer
    :postcondition: determine whether the character key 'HP' is greater than 0
    :return: whether the character key 'HP' is greater than 0, as a boolean

    >>> player = {"X-coordinate": 3, "Y-coordinate": 4, "HP": 1}
    >>> is_alive(player)
    True

    >>> player["HP"] -= 1
    >>> is_alive(player)
    False
    """
    return character["HP"] > 0


def get_character_name() -> str:
    """
    Get input for the character's name and make sure it is not empty.

    :postcondition: get the character's name and make sure it is not empty
    :return: the character's name, as a string
    """
    colours = ansi_colours()

    while True:
        name = input(f"\"What's your {colours["blue"]}name{colours["end"]}?\" ")
        if name == "":
            print(f"Please enter at least one character for your name.")
        else:
            return name


def remove_item(character: dict, item: dict):
    """
    Remove item from character's 'Items' list.

    :param character: a dictionary with key 'Items' set to a list, and a key 'Name'
    :param item: a dictionary with key 'Name' set to either 'Garden Shears' or 'Diatomaceous Earth'
    :precondition: character must be a dictionary with key 'Items' set to a list, and a key 'Name'
    :precondition: item must be a dictionary with key 'Name' set to either 'Garden Shears' or 'Diatomaceous Earth'
    :postcondition: remove item from the character's 'Items' list, if it exists

    >>> test_character = {"Name": "Monty", "Items": [{"Name": "Garden Shears"}]}
    >>> test_item = {"Name": "Garden Shears"}
    >>> test_character["Items"]
    [{'Name': 'Garden Shears'}]

    >>> remove_item(test_character, test_item)
    >>> test_character["Items"]
    []
    """
    try:
        character["Items"].remove(item)
    except ValueError:
        f"{character["Name"]} does not have {item["Name"]}."


def insect_spot_available(character: dict) -> bool:
    """
    Check if character has fewer beneficial insects than their current level.

    :param character: a dictionary with key 'Beneficial Insects' set to a dict and key 'Level' set to an integer
    :precondition: character must be a dictionary with key 'Beneficial Insects' set to a list and key 'Level' set
                   to an integer
    :postcondition: determine if the character has fewer beneficial insects than their current level
    :return: whether the character has fewer beneficial insects than their current level, as a boolean

    >>> test_character = {"Level": 2, "Beneficial Insects": [{"Name": "Ladybug"}]}
    >>> insect_spot_available(test_character)
    True

    >>> test_character = {"Level": 2, "Beneficial Insects": [{"Name": "Ladybug"}, {"Name": "Hoverfly"}]}
    >>> insect_spot_available(test_character)
    False
    """
    return len(character["Beneficial Insects"]) < character["Level"]


def add_beneficial_insect(character: dict, insect: dict):
    """
    Add the beneficial insect to character's 'Beneficial Insects' list.

    :param character: a dictionary with key 'Beneficial Insects' set to a list
    :param insect: a dictionary
    :precondition: character must be a dictionary with key 'Beneficial Insects' set to a list
    :precondition: insect must be a dictionary
    :postcondition: add insect to the character's 'Beneficial Insects' list

    >>> test_character = {"Beneficial Insects": []}
    >>> test_insect = {"Name": "Ladybug"}
    >>> add_beneficial_insect(test_character, test_insect)
    >>> test_character["Beneficial Insects"]
    [{'Name': 'Ladybug'}]
    """
    character["Beneficial Insects"].append(insect)


def remove_beneficial_insect(character: dict, dead_insect: dict):
    """
    Remove the dead beneficial insect from a character's 'Beneficial Insects' list.

    :param character: a dictionary with key 'Beneficial Insects' set to a list
    :param dead_insect: a dictionary with key 'Name' set to a string and key 'HP' set to an integer
    :precondition: character must be a dictionary with key 'Beneficial Insects' set to a list
    :precondition: dead_insect must be a dictionary with key 'Name' set to a string and key 'HP' set to an integer
    :postcondition: remove dead_insect from the character's 'Beneficial Insects' list if the insect's 'Name' matches and
                    the insect has fewer than 1 HP

    >>> test_character = {"Beneficial Insects": [{"Name": "Ladybug", "HP": 0}]}
    >>> test_insect = {"Name": "Ladybug", "HP": 0}
    >>> remove_beneficial_insect(test_character, test_insect)
    >>> test_character["Beneficial Insects"]
    []
    """
    for insect in character["Beneficial Insects"]:
        if insect["Name"] == dead_insect["Name"] and dead_insect["HP"] < 1:
            character["Beneficial Insects"].remove(dead_insect)
            break
