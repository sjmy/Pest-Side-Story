"""
Sam Mynott
A00542458

A simple game where a character starts in the top left room of a 2D game board and tries to reach the bottom right
room before their HP hits 0. When entering a new room, the character has a 25% chance of playing a number guessing game
with a cat. If the character loses the guessing game, they lose 1 HP.
"""

from colours import ansi_colours
from board import make_board, print_board, describe_current_location, validate_move, get_tile_descriptions
from character import (make_character, print_status, move_character, character_has_levelled, level_up_character,
                       is_alive, get_character_name, remove_item, add_beneficial_insect, remove_beneficial_insect,
                       insect_spot_available)
from creatures_and_items import make_garden_shears, make_diatomaceous_earth, make_ant_queen, is_ant_queen_found, \
    there_are_items, there_are_aphids, make_aphid, there_are_ants, make_ant, there_are_beneficial_insects, make_insect
from text import (ant_encounter_text, ant_attack_dialogue, aphid_encounter_text, aphid_death_verb,
                  insect_encounter_text, get_title, start_game, get_game_rules, get_trivia_questions, print_attack_menu,
                  print_trivia_menu, print_directions_menu)
import random


def get_directions_menu() -> dict:
    """

    :return:
    """
    directions_menu = {1: "North", 2: "South", 3: "East", 4: "West"}
    return directions_menu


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
        collect_xp(character, insect)
        return True

    print("\"Wrong.\"")
    print(f"{colours["blue"]}{insect["Name"]}{colours["end"]} flies away, disappointed.")
    return False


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
