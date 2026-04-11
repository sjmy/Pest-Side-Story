"""
Sam Mynott
A00542458

A simple game where a character starts in the top left room of a 2D game board and tries to reach the bottom right
room before their HP hits 0. When entering a new room, the character has a 25% chance of playing a number guessing game
with a cat. If the character loses the guessing game, they lose 1 HP.
"""

from colours import ansi_colours
import random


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

    for row in range(rows):
        for col in range(columns):
            board[(row, col)] = random.choice(room_descriptions)

    return board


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

    print("+", end="")
    for square in range(columns):
        print("-", end="")
    print("+")

    for key in board.keys():
        if key == "Rows" or key == "Columns":
            continue

        row, col = key[0], key[1]

        if col == 0:
            print("|", end="")

        if (row, col) == character_position:
            print(character["Name"][0], end="")
            continue

        print(" ", end="")

        if col == columns - 1:
            print("|")

    print("+", end="")
    for square in range(columns):
        print("-", end="")
    print("+")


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


def get_direction() -> str:
    """
    Print a numbered list of cardinal directions and ask the user to enter the direction they wish to travel.

    :postcondition: continually ask the user for a valid integer that exists as a key in directions until one is found
    :return: the cardinal direction that correlates to user_choice in directions, as a string in title case
    """
    directions = {1: "North", 2: "South", 3: "East", 4: "West"}
    error_message = "Please enter an integer from 1 to 4."
    prompt = "\nEnter a menu number: "

    print("\nWhere would you like to go?\n")
    for menu_number, direction in directions.items():
        print(f"\t{menu_number}. {direction}")

    while True:
        user_choice = get_input_and_convert(error_message, prompt)
        print()

        if user_choice not in directions.keys():
            print("That is not a valid menu option. Please enter an integer from 1 to 4.")
        else:
            return directions[user_choice]


def get_attack(character: dict) -> int:
    """
    Print a numbered list of available attack options.

    :param character:
    :precondition:
    :postcondition:
    :return:
    """
    character_items = character.get("Items", [])
    character_insects = character.get("Beneficial Insects", [])
    menu = {1: character}

    if len(character_items) > 0:
        for menu_number, item in enumerate(character_items, len(menu) + 1):
            menu[menu_number] = item

    if len(character_insects) > 0:
        for menu_number, item in enumerate(character_insects, len(menu) + 1):
            menu[menu_number] = item

    error_message = f"Please enter an integer from 1 to {len(menu)}."
    prompt = "\n\tEnter a menu number: "

    print("\tChoose attack:\n")
    for menu_number, option in menu.items():
        if menu_number == 1:
            print(f"\t\t{menu_number}. Use Fists")
            continue
        print(f"\t\t{menu_number}. {option["Name"]} Attack")

    while True:
        user_choice = get_input_and_convert(error_message, prompt)
        print()

        if user_choice not in menu.keys():
            print(f"\tThat is not a valid menu option. Please enter an integer from 1 to {len(menu)}.")
        if user_choice == 1:
            print(f"\tUse fists! ", end="")
            return character["Attack"] * character["Level"]
        else:
            print(f"\t{menu[user_choice]["Name"]} Attack! ", end="")
            return menu[user_choice]["Attack"] * character["Level"]


def get_input_and_convert(error_message: str, prompt: str = "Enter input: ") -> int:
    """
    Get user input and convert to an integer.

    :param error_message: a string containing a relevant error message for the required input
    :param prompt: a string containing a relevant prompt for the required input, defaults to 'Enter input: '
    :precondition: error_message must be a string
    :postcondition: print the prompt, get the user's input, convert the input to an integer
    :return: user input, as an integer
    """
    while True:
        try:
            user_input = int(input(prompt))
        except ValueError:
            print(f"\n{error_message}")
        else:
            return user_input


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

    if user_location in board.keys():
        return True
    return False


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


def there_are_aphids() -> bool:
    """
    Check for aphids.

    There is a 50% chance of encountering aphids.

    :postcondition: ensure that aphids are encountered 50% of the time
    :return: whether aphids have been encountered, as a boolean
    """
    return random.randint(1, 2) == 1


def there_are_ants() -> bool:
    """
    Check for ants.

    There is a 50% chance of encountering ants.

    :postcondition: ensure that ants are encountered 33% of the time
    :return: whether ants have been encountered, as a boolean
    """
    return random.randint(1, 2) == 1


def there_are_beneficial_insects() -> bool:
    """
    Check for beneficial insects.

    There is a 33% chance of encountering a beneficial insect.

    :postcondition: ensure that a beneficial insect is encountered 50% of the time
    :return: whether a beneficial insect has been encountered, as a boolean
    """
    return random.randint(1, 3) == 1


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
    {'Name': 'Farmer Ant', 'HP': 4, 'Max HP': 4, 'Attack': 1}

    >>> test_character["Level"] = 2
    >>> make_ant(test_character)
    {'Name': 'Soldier Ant', 'HP': 7, 'Max HP': 7, 'Attack': 2}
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


def fight_ant(character: dict, ant: dict):
    """
    Fight the ant.

    If level 1, it’s a Farmer Ant, will run away if threatened.
    If level 2, it’s a Soldier Ant, will fight. Attack with garden shears, diatomaceous earth, or beneficial insect.
    If level 3, it’s a Queen's Guard Ant, will fight. Dragonfly will almost kill it.

    :param character:
    :param ant:
    :precondition:
    :postcondition:
    :return:
    """
    colours = ansi_colours()
    ant_type = ant.get("Name", "Farmer Ant")
    fight_round = 1

    print(f"\n\t{colours["yellow"]}=== FIGHT! ==={colours["end"]}")
    print(f"\tThe {colours["red"]}{ant_type}{colours["end"]} notices your presence and scurries towards you for"
          f" inspection.\n")
    print(f"\t\"Hey! You're not supposed to be here!\", the {colours["red"]}{ant_type}{colours["end"]} yelps. \"This is"
          f" a legitimate operation! Leave us alone!\"")

    while is_alive(character) and is_alive(ant):
        print(f"\n\t{colours["yellow"]}ROUND {fight_round}{colours["end"]}")
        attack_target(ant, get_attack(character))
        if not is_alive(ant):
            break
        print(ant_attack_dialogue(ant), end="")
        if ant_type == "Farmer Ant":
            print(f" The {colours["red"]}{ant_type}{colours["end"]} cowers and runs away.\n")
            break
        print(f"\n\tThe {colours["red"]}{ant_type}{colours["end"]} attacks! ", end="")
        attack_target(choose_target(character), ant["Attack"])
        fight_round += 1

    if ant_type != "Farmer Ant":
        print(f"\tThe {ant_type} is dead!")
    if not is_alive(character):
        return
    collect_xp(character, ant)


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


def ant_attack_dialogue(ant: dict) -> str:
    """
    Choose an attack dialogue based on the type of ant.

    :param ant: a dictionary with key 'Name'
    :precondition: ant must be a dictionary with key 'Name'
    :postcondition: select a string of dialogue based on the type of the ant
    :return: a string of dialogue based on the type of the ant
    """
    ant_type = ant.get("Name")
    farmer_ant_dialogue = [
        "\t\"I'm just a farmer, I didn't sign up for this!\"",
        "\t\"I'm telling! Mom!!\"",
        "\t\"My precious honeydew! My sweet, sweet aphid poop!\""
    ]
    soldier_ant_dialogue = [
        "\t\"I'm doing my part!\"",
        "\t\"Back off! Get your own aphid poop!\"",
        "\t\"This is why I joined the army!\""
    ]
    queens_guard_ant_dialogue = [
        "\t\"The Queen must be protected at all costs.\"",
        "\t\"For the Queen!\"",
        "\t\"Long live the Queen!\""
    ]

    if ant_type == "Soldier Ant":
        return random.choice(soldier_ant_dialogue)
    if ant_type == "Queen's Guard Ant":
        return random.choice(queens_guard_ant_dialogue)
    return random.choice(farmer_ant_dialogue)


def attack_target(target: dict, attack: int):
    """
    Reduce the HP of the target by the attack value.

    :param target: a dictionary with key 'HP' set to an integer value
    :param attack: an integer
    :precondition: target must be a dictionary with key 'HP' set to an integer value
    :precondition: attack must be an integer
    :postcondition: reduce the value of target key 'HP' by the attack value
    """
    colours = ansi_colours()
    attack_colour = colours["red"]
    target["HP"] -= attack

    if target["Name"] not in ["Aphid", "Farmer Ant", "Soldier Ant", "Queen's Guard Ant"]:
        attack_colour = colours["blue"]
    print(f"{attack_colour}{target["Name"]}{colours["end"]} loses {attack} HP.")


def make_aphid() -> dict:
    """
    Make an aphid.

    :postcondition: create a dictionary with key 'Name' set to 'Aphid', key 'HP' set to 1, key 'Max HP' set to 1, and
                    key 'Attack' set to 0
    :return: a dictionary with key 'Name' set to 'Aphid', key 'HP' set to 1, key 'Max HP' set to 1, and
             key 'Attack' set to 0
    """
    return {"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0}


def destroy_aphids(character: dict):
    """
    Destroy aphids.

    :param character: a dictionary with key 'Level' set to an integer and key 'Beneficial Insects' set to a list
    :precondition: character must be a dictionary with key 'Level' set to an integer and key 'Beneficial Insects' set to
                   a list
    :postcondition: choose a random number of aphids between 1 and 4 inclusive, describe their deaths, and collect xp
    """
    colours = ansi_colours()
    aphids = [make_aphid() for _ in range(random.randint(2, 4))]
    attack_options = [insect for insect in character["Beneficial Insects"]]
    attack_options.append(character)
    fight_round = 1
    adjectives = ["kills", "slays", "murders", "destroys", "slaughters", "butchers", "crushes", "pulverizes", "smashes",
                  "smushes", "squishes", "obliterates"]

    print(f"\n\t{colours["yellow"]}=== FIGHT! ==={colours["end"]}")
    print(f"\tThe {colours["red"]}Aphids{colours["end"]} sit there like idiots, completely unaware of their "
          f"surroundings.")

    for aphid in aphids:
        print(f"\n\t{colours["yellow"]}ROUND {fight_round}{colours["end"]}")
        attack_target(aphid, get_attack(character))
        print(f"\t{colours["blue"]}{random.choice(attack_options)["Name"]}{colours["end"]} {random.choice(adjectives)} "
              f"an {colours["red"]}{aphid["Name"]}{colours["end"]}.")
        fight_round += 1
        collect_xp(character, aphid)

    print(f"\tThe {colours["red"]}Aphids{colours["end"]} are dead!")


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
    {'Name': 'Dragonfly', 'HP': 20, 'Max HP': 20, 'Attack': 7}
    """
    insect = {"Name": "Ladybug", "HP": 10, "Max HP": 10, "Attack": 2}
    character_level = character["Level"]

    if character_level == 2:
        insect["Name"] = "Hoverfly"
        insect["HP"] = 12
        insect["Max HP"] = 12
        insect["Attack"] = 4
    elif character_level > 2:
        insect["Name"] = "Dragonfly"
        insect["HP"] = 20
        insect["Max HP"] = 20
        insect["Attack"] = 7
    return insect


def insect_spot_available(character: dict) -> bool:
    """
    Check if character has fewer beneficial insects than their current level.

    :param character: a dictionary with key 'Beneficial Insects' set to a dict and key 'Level' set to an integer
    :precondition: character must be a dictionary with key 'Beneficial Insects' set to a dictionary and key 'Level' set
                   to an integer
    :postcondition: determine if the character has fewer beneficial insects than their current level
    :return: whether the character has fewer beneficial insects than their current level, as a boolean
    """
    return len(character["Beneficial Insects"]) < character["Level"]


def answer_insect_riddle(character: dict, insect: dict) -> bool:
    """
    Answer the beneficial insect's riddle.

    :param character:
    :param insect:
    :precondition:
    :postcondition:
    :return:
    """
    return True


def add_beneficial_insect(character: dict, insect: dict):
    """
    Add the beneficial insect to character's 'Beneficial Insects' list.

    :param character: a dictionary with key 'Beneficial Insects' set to a list
    :param insect: a dictionary
    :precondition: character must be a dictionary with key 'Beneficial Insects' set to a list
    :precondition: insect must be a dictionary
    :postcondition: add insect to the character's 'Beneficial Insects' list
    """
    character["Beneficial Insects"].append(insect)


def guessing_game(character: dict):
    """
    Ask the user to guess an integer between 1 and 5 inclusive.

    If the user guesses incorrectly, the character loses 1 HP.

    :param character: a dictionary with key 'Health' set to an integer
    :precondition: character must be a dictionary with key 'Health' set to an integer
    :postcondition: if the user guesses incorrectly, the character key 'Health' value is decreased by 1
    """
    lower = 1
    upper = 5
    secret_number = random.randint(lower, upper)
    error_message = "Please enter an integer."
    prompt = (f"\"I'm thinking of a number between {lower} and {upper} inclusive,\" the cat says. "
              f"\"Can you guess what it is?\" ")

    print("A dark grey cat sits at your feet and looks at you.")
    while True:
        guess = get_input_and_convert(error_message, prompt)

        if guess == secret_number:
            print("\n\"Correct!\" The cat loses interest and walks away.")
            break

        if guess < lower or guess > upper:
            print(f"\nPlease enter an integer between {lower} and {upper} inclusive.")
        else:
            character["HP"] -= 1
            print(f"\n\"The number was {secret_number}; how embarrassing for you.\"\n"
                  f"The cat darts behind you and scampers up the wall to a small platform above the door.\n"
                  f"It sits and looks down on you.\n"
                  f"\n-1 HP\nYou now have {character["HP"]} health.")
            break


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


def game():
    """
    Create game components and start game loop.

    :postcondition: game loops until character is out of HP or character reaches bottom right square of the board
    """
    colours = ansi_colours()
    rows = 10
    columns = 10
    board = make_board(rows, columns)
    achieved_goal = False

    name = input(f"You open your eyes. What's your {colours["blue"]}name{colours["end"]}? ")
    character = make_character(name)

    describe_current_location(board, character)
    print(f"\nOn the wall to your left, there is a {rows}x{columns} grid. Someone has marked the top left\n"
          f"square with a red 'X' and scribbled 'YOU ARE HERE' next to it. The bottom right square is\n"
          f"hastily circled with the same red marker. Next to it, another message: 'GO HERE TO ESCAPE'")

    print_board(board, character)
    print_status(character)

    while is_alive(character) and not achieved_goal:
        direction = get_direction()
        valid_move = validate_move(board, character, direction)

        if valid_move:
            move_character(character, direction)
            describe_current_location(board, character)
            achieved_goal = check_if_goal_attained(rows, columns, character)

            if achieved_goal:
                break

            if there_are_aphids():
                print("Aphids!")
                if there_are_ants():
                    print(f"Ant! {character["Name"]} is {character["Level"]}")
                    ant = make_ant(character)
                    fight_ant(character, ant)
                if not is_alive(character):
                    break
                print("Destroy aphids!")
                destroy_aphids(character)
            elif insect_spot_available(character) and there_are_beneficial_insects():
                print(f"Insect spot available! Current beneficial insects: {character["Beneficial Insects"]}")
                insect = make_insect(character)
                if answer_insect_riddle(character, insect):
                    print(f"Riddle answered correctly! Add {insect}")
                    add_beneficial_insect(character, insect)

            if character_has_levelled(character):
                print("Level up!")
                level_up_character(character)
        else:
            print("You cannot go that way. Try again.")

    if achieved_goal:
        print("There's an exit sign above a door on the south wall. You walk towards it and cautiously open it.\n"
              "\nCongratulations! You escaped!")
    else:
        print("\nGame over! You ran out of HP.")


def main():
    """
    Drive the program.
    """
    game()


if __name__ == "__main__":
    main()
