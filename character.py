"""
Sam Mynott
A00542458

Character module containing all functions related to the character.
"""

from colours import ansi_colours
import random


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


def print_status(character: dict):
    """

    :param character:
    :raises ValueError:
    :raises ValueError:
    :raises ValueError:
    :raises ValueError:
    :raises ValueError:
    :raises ValueError:
    :raises ValueError:
    :return:
    """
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

    print(name)
    print(f"Level {level} | HP: {hp}/{max_hp} | XP: {xp}", end=" ")

    if character["Level"] == 1:
        print(f"({10 - xp} XP to next level)")
    elif character["Level"] == 2:
        print(f"({25 - xp} XP to next level)")
    else:
        print(f"Max level!")

    if len(items) > 0:
        print(f"\nItems:")
    for item in items:
        print(f"{item["Name"]} | Attack: {item["Attack"]}")

    if len(insect_friends) > 0:
        print(f"\nBeneficial Insect Friends:")
    for friend in insect_friends:
        print(f"{friend["Name"]} | HP: {friend["HP"]}/{friend["HP"]} | Attack: {friend["Attack"]}")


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
    Increase the character level by one.

    :param character: a dictionary containing the key 'Level' set to an integer
    :precondition: character must be a dictionary containing the key 'Level' set to an integer
    :postcondition: increase character level by one

    >>> player = {"Name": "Monty", "Level": 1}
    >>> level_up_character(player)
    Level up! You are now level 2!
    >>> player["Level"]
    2
    """
    character["Level"] += 1
    print(f"Level up! You are now level {character["Level"]}!")


def collect_xp(character: dict, creature: dict):
    """
    Increase the character's XP by half the enemy's attack value plus 1.

    :param character: a dictionary with key 'XP' set to an integer
    :param creature: a dictionary with key 'Attack' set to an integer
    :precondition: character must be a dictionary with keys 'Level' and 'XP' set to integers
    :precondition: creature must be a dictionary with key 'Attack' set to an integer
    :postcondition: increase the character's XP by half the enemy's attack value plus 1
    """
    colours = ansi_colours()
    xp = creature["Attack"] // 2 + 1
    character["XP"] += xp
    print(f"\t{colours["blue"]}{character["Name"]}{colours["end"]} gains {xp} XP.")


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