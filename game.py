"""
Sam Mynott
A00542458

A simple game where a character starts in the top left room of a 2D game board and tries to reach the bottom right
room before their HP hits 0. When entering a new room, the character has a 25% chance of playing a number guessing game
with a cat. If the character loses the guessing game, they lose 1 HP.
"""
from collections.abc import Generator

from colours import ansi_colours
from board import make_board, print_board, describe_current_location, validate_move, get_tile_descriptions
from character import (make_character, print_status, move_character, character_has_levelled, level_up_character,
                       is_alive, get_character_name)
from text import (ant_encounter_text, ant_attack_dialogue, aphid_encounter_text, aphid_death_verb,
                  insect_encounter_text, get_title, start_game, get_game_rules)
import random


def get_directions_menu() -> dict:
    """

    :return:
    """
    directions_menu = {1: "North", 2: "South", 3: "East", 4: "West"}
    return directions_menu


def print_directions_menu(menu: dict):
    """

    :precondition:
    :postcondition:
    :return:
    """
    print("\nWhere would you like to go?\n")
    for menu_number, direction in menu.items():
        print(f"\t{menu_number}. {direction}")


def get_attack_menu(character: dict) -> dict:
    """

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
        for menu_number, insect in enumerate(character_insects, len(menu) + 1):
            menu[menu_number] = insect

    return menu


def print_attack_menu(menu: dict):
    """

    :return:
    """
    print("Choose attack:\n")
    for menu_number, option in menu.items():
        if menu_number == 1:
            print(f"\t{menu_number}. Use Fists")
            continue
        print(f"\t{menu_number}. {option["Name"]} Attack")


def get_user_choice(menu: dict):
    """

    :param menu:
    :return:
    """
    error_message = f"Please enter an integer from 1 to {len(menu)}."
    while True:
        user_choice = get_input_and_convert(error_message)
        print()

        if user_choice not in menu.keys():
            print(f"That is not a valid menu option. Please enter an integer from 1 to {len(menu)}.")
        else:
            return menu[user_choice]


def get_input_and_convert(error_message: str) -> int:
    """
    Get user input and convert to an integer.

    :param error_message: a string containing a relevant error message for the required input
    :precondition: error_message must be a string
    :postcondition: print the prompt, get the user's input, convert the input to an integer
    :return: user input, as an integer
    """
    while True:
        try:
            user_input = int(input("\nEnter a menu number: "))
        except ValueError:
            print(f"\n{error_message}")
        else:
            return user_input


def character_attack(character: dict, creature: dict):
    """

    :param character:
    :param creature:
    :return:
    """
    attack_menu = get_attack_menu(character)
    print_attack_menu(attack_menu)
    attacker = get_user_choice(attack_menu)
    attack_value = get_attack_value(attacker, character)
    attack_target(creature, attack_value, character)
    return attacker


def get_attack_value(attacker: dict, character: dict) -> int:
    """
    Print a numbered list of available attack options.

    :param attacker:
    :param character:
    :precondition:
    :postcondition:
    :return:
    """
    colours = ansi_colours()
    attack_value = attacker["Attack"] * character["Level"] // 2
    attacker_name = attacker["Name"]

    if attacker is character:
        print("Use fists!")
        return character["Attack"] * character["Level"]
    elif attacker_name == "Diatomaceous Earth":
        uses_remaining = next(attacker["Throw"])
        if uses_remaining == 0:
            for item in character["Items"]:
                if item["Name"] == "Diatomaceous Earth":
                    remove_item(character, item)
        else:
            attacker["Remaining"] = uses_remaining
    print(f"{colours["blue"]}{attacker_name}{colours["end"]} Attack!")
    return attack_value


def attack_target(target: dict, attack: int, character: dict):
    """
    Reduce the HP of the target by the attack value.

    :param target: a dictionary with key 'HP' set to an integer value
    :param attack: an integer
    :param character:
    :precondition: target must be a dictionary with key 'HP' set to an integer value
    :precondition: attack must be an integer
    :postcondition: reduce the value of target key 'HP' by the attack value
    """
    colours = ansi_colours()
    attack_colour = colours["red"]

    if target["Name"] not in ["Aphid", "Farmer Ant", "Soldier Ant", "Queen's Guard Ant", "Ant Queen"]:
        attack_colour = colours["blue"]

    if target["Name"] in ["Garden Shears", "Diatomaceous Earth"]:
        print(f"{attack_colour}{target["Name"]}{colours["end"]} is destroyed.")
        remove_item(character, target)
    else:
        target["HP"] -= attack
        if target["HP"] > 0:
            print(f"{attack_colour}{target["Name"]}{colours["end"]} loses {attack} HP. {colours["bright_green"]}"
                  f"{int(target["HP"])}{colours["end"]}/{colours["bright_green"]}{target["Max HP"]}{colours["end"]} "
                  f"{colours["bright_white"]}HP{colours["end"]}")
        elif attack_colour == colours["blue"]:
            print(f"{attack_colour}{target["Name"]}{colours["end"]} is dead.")
            remove_beneficial_insect(character, target)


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

    if ant_type == "Ant Queen":
        print(f"\n{colours["bright_magenta"]}=== FIGHT THE ANT QUEEN! ==={colours["end"]}")
    else:
        print(f"\n{colours["yellow"]}=== FIGHT THE ANT! ==={colours["end"]}")
    ant_encounter_text(ant)

    while is_alive(character) and is_alive(ant):
        print(f"\n{colours["yellow"]}ROUND {fight_round}{colours["end"]}")
        attacker = character_attack(character, ant)
        if not is_alive(ant):
            break
        ant_attack_dialogue(ant)
        if ant_type == "Farmer Ant":
            break
        print(f"\nThe {colours["red"]}{ant_type}{colours["end"]} attacks!")
        attack_target(attacker, ant["Attack"], character)
        fight_round += 1

    if not is_alive(ant):
        print(f"The {colours["red"]}{ant_type}{colours["end"]} is dead!")
    if not is_alive(character):
        return
    collect_xp(character, ant)


def fight_aphids(character: dict, aphids: list):
    """
    Fight aphids.

    :param character: a dictionary with key 'Name'
    :param aphids: a list of dictionaries, each with key 'Name'
    :precondition: character must be a dictionary with key 'Name'
    :precondition: aphids must be a list of dictionaries, each with key 'Name'
    :postcondition: execute a battle loop that calls encounter and attack text, attack and xp collection functions for
                    each aphid
    """
    colours = ansi_colours()

    fight_round = 1

    print(f"\n{colours["yellow"]}=== KILL THE APHIDS! ==={colours["end"]}")
    aphid_encounter_text()

    for aphid in aphids:
        print(f"\n{colours["yellow"]}ROUND {fight_round} of {len(aphids)}{colours["end"]}")
        attacker = character_attack(character, aphid)
        if attacker["Name"] == "Diatomaceous Earth" or attacker["Name"] == "Garden Shears":
            print(f"{colours["blue"]}{character["Name"]}{colours["end"]} {aphid_death_verb()} an "
                  f"{colours["red"]}{aphid["Name"]}{colours["end"]} with "
                  f"{colours["blue"]}{attacker["Name"]}{colours["end"]}.")
        else:
            print(f"{colours["blue"]}{attacker["Name"]}{colours["end"]} {aphid_death_verb()} an "
                  f"{colours["red"]}{aphid["Name"]}{colours["end"]}.")
        fight_round += 1
        collect_xp(character, aphid)

    print(f"The {colours["red"]}Aphids{colours["end"]} are dead!")


def throw_diatomaceous_earth() -> Generator[int]:
    """
    Reduce the remaining uses of the diatomaceous earth object by 1.

    Uses a generator to yield the remaining uses of this instance of diatomaceous earth.

    :postcondition: set the uses to 3, and reduce uses by 1 and yield the remaining uses every time this function is
                    called
    """
    uses = 3
    while uses > 0:
        uses -= 1
        yield uses


def make_diatomaceous_earth() -> dict:
    """
    Create a diatomaceous earth item.

    :postcondition: create a dictionary with key 'Name' set to 'Diatomaceous Earth', key 'Attack' set to 4, key
                    'Remaining' set to 3, and key 'Throw' set to throw_diatomaceous_earth()
    :return: a dictionary with key 'Name' set to 'Diatomaceous Earth', key 'Attack' set to 4, key 'Remaining' set to 3,
             and key 'Throw' set to throw_diatomaceous_earth()
    """
    throw = throw_diatomaceous_earth()
    return {"Name": "Diatomaceous Earth", "Attack": 4, "Remaining": 3, "Throw": throw}


def make_garden_shears() -> dict:
    """
    Create a garden shears item.

    :postcondition: create a dictionary with key 'Name' set to 'Garden Shears' and key 'Attack' set to 3
    :return: a dictionary with key 'Name' set to 'Garden Shears' and key 'Attack' set to 3
    """
    return {"Name": "Garden Shears", "Attack": 3}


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
    print(f"{colours["blue"]}{character["Name"]}{colours["end"]} gains {xp} XP.")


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
    """
    character_items = character["Items"]

    if len(character_items) > 1:
        return False

    result = random.randint(1, 3)

    if result == 1 or result == 2:
        return True
    return False


def get_item(character: dict):
    """

    :param character:
    :return:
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


def remove_item(character: dict, item: dict):
    """
    Remove item from character's 'Items' list.

    :param character: a dictionary with key 'Items' set to a list
    :param item: a dictionary with key 'Name' set to either 'Garden Shears' or 'Diatomaceous Earth'
    :precondition: character must be a dictionary with key 'Items' set to a list
    :precondition: item must be a dictionary with key 'Name' set to either 'Garden Shears' or 'Diatomaceous Earth'
    :postcondition: remove item from the character's 'Items' list, if it exists
    """
    try:
        character["Items"].remove(item)
    except ValueError:
        f"{character["Name"]} does not have {item["Name"]}."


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


def make_aphid() -> dict:
    """
    Make an aphid.

    :postcondition: create a dictionary with key 'Name' set to 'Aphid', key 'HP' set to 1, key 'Max HP' set to 1, and
                    key 'Attack' set to 0
    :return: a dictionary with key 'Name' set to 'Aphid', key 'HP' set to 1, key 'Max HP' set to 1, and
             key 'Attack' set to 0
    """
    return {"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0}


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


def answer_insect_trivia(character: dict, insect: dict, trivia_question: dict, answer_menu: dict) -> bool:
    """
    Answer the beneficial insect's trivia question.

    :param character:
    :param insect:
    :param trivia_question:
    :param answer_menu:
    :precondition:
    :postcondition:
    :return:
    """
    colours = ansi_colours()
    print(f"\n{colours["bright_green"]}=== BENEFICIAL INSECT TRIVIA! ==={colours["end"]}")
    print(f"You've met a {colours["blue"]}{insect["Name"]}{colours["end"]}!\n")

    insect_encounter_text(character)
    print_trivia_menu(trivia_question, answer_menu)
    answer = get_user_choice(answer_menu)

    if answer == trivia_question["Answer"]:
        print("\"Correct!\"")
        print(f"{colours["blue"]}{insect["Name"]}{colours["end"]} joins you!")
        return True

    print("\"Wrong.\"")
    print(f"{colours["blue"]}{insect["Name"]}{colours["end"]} flies away, disappointed.")
    return False


def get_trivia_questions() -> Generator[tuple[dict, dict]]:
    """

    :postcondition:
    :return:
    """
    italics = "\x1B[3m"
    end = "\x1B[0m"
    trivia = [({"Question": f"\"In {italics}Star Trek: The Original Series{end}, who played the character Lieutenant "
                            f"Uhura?\"", "Answer": "Nichelle Nichols"},
               {1: "Grace Jones", 2: "Michelle Michaels", 3: "Nichelle Nichols"}),
              ({"Question": f"\"In {italics}Escape From New York{end}, what is the name of the character played by "
                            f"Kurt Russell?\"", "Answer": "Snake Plissken"},
               {1: "Snake Plissken", 2: "Monty Python", 3: "Solid Snake"}),
              ({"Question": f"\"In the 1986 film {italics}Flight of the Navigator{end}, who voices Max, the robotic "
                            f"commander of the ship?\"", "Answer": "Paul Reubens"},
               {1: "Michael J. Fox", 2: "Paul Reubens", 3: "Balki Bartokomous"}),
              ({"Question": f"\"In {italics}Monty Python and the Holy Grail{end}, what gift do the Knights Who Say "
                            f"'Ni!' request?\"", "Answer": "A shrubbery"},
               {1: "A shrubbery", 2: "A European swallow", 3: "A newt"}),
              ({"Question": "\"What state was Dolly Parton born in?\"", "Answer": "Tennessee"},
               {1: "Alabama", 2: "Kentucky", 3: "Tennessee"}),
              ({"Question": f"\"How old was Cher when she released her 1998 hit {italics}Believe{end}?\"",
                "Answer": "52"},
               {1: "60", 2: "56", 3: "52"}),
              ({"Question": f"\"In {italics}Sesame Street{end}, what character's death was used to gently introduce "
                            f"children to the sensitive topic?\"", "Answer": "Mr. Hooper"},
               {1: "Gordon", 2: "Mr. Hooper", 3: "Susan"}),
              ({"Question": "\"Who was the captain of the 1993 Montreal Canadiens team that won the Stanley Cup?\"",
                "Answer": "Guy Carbonneau"},
               {1: "Kirk Muller", 2: "Guy Carbonneau", 3: "Denis Savard"}),
              ({"Question": f"\"What video game is played in the final round of the Video Armageddon tournament in the "
                            f"1989 film {italics}The Wizard{end}?\"", "Answer": "Super Mario Bros. 3"},
               {1: "Double Dragon", 2: "Super Mario Bros.", 3: "Super Mario Bros. 3"}),
              ({"Question": "\"Freddie Mercury was born in what now-defunct African country?\"", "Answer": "Zanzibar"},
               {1: "Zanzibar", 2: "Zaire", 3: "Rhodesia"})]

    random.shuffle(trivia)
    while trivia:
        for trivia_question in trivia:
            yield trivia_question


def print_trivia_menu(trivia_question: dict, answer_menu: dict):
    """

    :precondition:
    :postcondition:
    :return:
    """
    print(f"\n{trivia_question["Question"]}\n")
    for menu_number, answer_option in answer_menu.items():
        print(f"\t{menu_number}. {answer_option}")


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


def remove_beneficial_insect(character: dict, dead_insect: dict):
    """
    Remove the dead beneficial insect from a character's 'Beneficial Insects' list.

    :param character: a dictionary with key 'Beneficial Insects' set to a list
    :param dead_insect: a dictionary
    :precondition: character must be a dictionary with key 'Beneficial Insects' set to a list
    :precondition: dead_insect must be a dictionary
    :postcondition: remove dead_insect from the character's 'Beneficial Insects' list
    """
    for insect in character["Beneficial Insects"]:
        if insect["Name"] == dead_insect["Name"] and dead_insect["HP"] < 1:
            character["Beneficial Insects"].remove(dead_insect)
            break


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
    """
    return (character["X-coordinate"], character["Y-coordinate"]) == (ant_queen["X-coordinate"],
                                                                      ant_queen["Y-coordinate"])


def game():
    """
    Create game components and start game loop.

    :postcondition: game loops until character is out of HP or character reaches bottom right square of the board
    """
    colours = ansi_colours()
    rows = 10
    columns = 10
    tile_descriptions = get_tile_descriptions()
    board = make_board(rows, columns, tile_descriptions)
    ant_queen = make_ant_queen(rows, columns)
    ant_queen_found = False
    questions = get_trivia_questions()

    start_game()
    name = get_character_name()
    character = make_character(name)
    get_game_rules(character)
    get_title()

    describe_current_location(board, character)

    while is_alive(character) and not ant_queen_found:
        print_board(board, character)
        print_status(character)
        directions_menu = get_directions_menu()
        print_directions_menu(directions_menu)
        direction = get_user_choice(directions_menu)
        valid_move = validate_move(board, character, direction)

        if valid_move:
            move_character(character, direction)
            describe_current_location(board, character)
            ant_queen_found = is_ant_queen_found(character, ant_queen)

            if ant_queen_found:
                break

            if there_are_items(character):
                get_item(character)

            if there_are_aphids():
                aphids = [make_aphid() for _ in range(random.randint(2, 3))]
                if there_are_ants():
                    ant = make_ant(character)
                    fight_ant(character, ant)
                if not is_alive(character):
                    break
                fight_aphids(character, aphids)
            elif insect_spot_available(character) and there_are_beneficial_insects():
                insect = make_insect(character)
                trivia_question, answer_menu = next(questions)
                if answer_insect_trivia(character, insect, trivia_question, answer_menu):
                    add_beneficial_insect(character, insect)

            if character_has_levelled(character):
                level_up_character(character)
        else:
            print("You cannot go that way. Try again.")

    if ant_queen_found:
        fight_ant(character, ant_queen)
        if is_alive(character):
            print(f"{colours["bright_cyan"]}\nCONGRATULATIONS!{colours["end"]}\n\nYou defeated the {colours["red"]}"
                  f"{ant_queen["Name"]}{colours["end"]}!\n\nThank you for playing {colours["bright_green"]}"
                  f"PEST SIDE STORY!{colours["end"]}")
        else:
            print(f"\nGame over! The {colours["red"]}{ant_queen["Name"]}{colours["end"]} killed you.")
    else:
        print("\nGame over! You ran out of HP.")


def main():
    """
    Drive the program.
    """
    game()


if __name__ == "__main__":
    main()
