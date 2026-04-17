"""
Sam Mynott
A00542458

A simple game where a character starts in the top left room of a 2D game board and tries to reach the bottom right
room before their HP hits 0. When entering a new room, the character has a 25% chance of playing a number guessing game
with a cat. If the character loses the guessing game, they lose 1 HP.
"""

from colours import ansi_colours
from board import make_board, print_board_and_status, describe_current_location, validate_move, get_tile_descriptions
from character import (make_character, print_status, move_character, character_has_levelled, level_up_character,
                       is_alive, get_character_name, remove_item, add_beneficial_insect, remove_beneficial_insect,
                       insect_spot_available)
from creatures_and_items import (make_ant_queen, is_ant_queen_found, there_are_items, there_are_aphids, make_aphid,
                                 there_are_ants, make_ant, there_are_beneficial_insects, make_insect, get_item)
from text import (ant_encounter_text, ant_attack_dialogue, aphid_encounter_text, aphid_death_verb,
                  insect_encounter_text, get_title, start_game, get_game_rules, get_trivia_questions, print_attack_menu,
                  print_trivia_menu, print_directions_menu, get_attack_menu, get_directions_menu)
import random


def get_user_choice(menu: dict):
    """
    Get a valid menu choice.

    :param menu: a dictionary with keys set to integers
    :precondition: menu must be a dictionary with keys set to integers
    :postcondition: get the value associated with the valid menu key
    :return: the value associated with the valid menu key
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


def character_attack(character: dict, creature: dict) -> dict:
    """
    Amalgamate functions to facilitate a character attack.

    :param character: a valid character dictionary
    :param creature: a valid ant or aphid dictionary
    :precondition: character must be a valid character dictionary
    :precondition: creature must be a valid ant or aphid dictionary
    :postcondition: get and print the attack menu, get the attacker, facilitate the attack
    :return: the attacker, as a dictionary
    """
    attack_menu = get_attack_menu(character)
    print_attack_menu(attack_menu)
    attacker = get_user_choice(attack_menu)
    attack_value = get_attack_value(attacker, character)
    attack_target(creature, attack_value, character)
    return attacker


def get_attack_value(attacker: dict, character: dict) -> int:
    """
    Get the attack value for the chosen attack.

    If the chosen attack is 'Diatomaceous Earth', update the remaining uses.

    :param attacker: a dictionary with key 'Name' set to a string and key 'Attack' set to an integer
    :param character: a valid character dictionary
    :precondition: attacker must be a dictionary with key 'Name' set to a string and key 'Attack' set to an integer
    :postcondition: character must be a valid character dictionary
    :return: the attack value, as an integer

    >>> test_attacker = {"Name": "Garden Shears", "Attack": 5}
    >>> test_character = {"Name": "Monty", "Attack": 5, "Level": 3}
    >>> get_attack_value(test_attacker, test_character)
    [1;34mGarden Shears[0m Attack!
    7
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

    :param target: a dictionary with key 'Name' set to a string, and keys 'HP' and 'Max HP' set to integers
    :param attack: an integer
    :param character: a valid character dictionary
    :precondition: target must be a dictionary with key 'HP' set to an integer value
    :precondition: attack must be an integer
    :precondition: character must be a valid character dictionary
    :postcondition: reduce the value of target key 'HP' by the attack value and remove the item or insect if 'HP'
                    is depleted

    >>> test_target = {"Name": "Sam", "HP": 5, "Max HP": 5}
    >>> test_character = {"Name": "Monty", "Level": 1}
    >>> test_attack = 2
    >>> attack_target(test_target, test_attack, test_character)
    [1;34mSam[0m loses 2 HP. [92m3[0m/[92m5[0m [97mHP[0m
    >>> test_target["HP"]
    3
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
    Fight the ant until the ant or character is dead, or the ant runs away.

    :param character: a valid character dictionary
    :param ant: a valid ant dictionary
    :precondition: character must be a valid character dictionary
    :precondition: ant must be a valid ant dictionary
    :postcondition: execute a battle loop until the ant or character is dead or the ant runs away, calling attack,
                    dialogue, and xp collection functions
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
            collect_xp(character, ant)
            break
        print(f"\nThe {colours["red"]}{ant_type}{colours["end"]} attacks!")
        attack_target(attacker, ant["Attack"], character)
        fight_round += 1

    if not is_alive(ant):
        print(f"The {colours["red"]}{ant_type}{colours["end"]} is dead!")
        collect_xp(character, ant)


def fight_aphids(character: dict, aphids: list):
    """
    Fight aphids until each aphid is destroyed.

    :param character: a valid character dictionary
    :param aphids: a list of valid ant dictionaries
    :precondition: character must be a valid character dictionary
    :precondition: aphids must be a list of valid ant dictionaries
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

    :param character: a dictionary with key 'Name' set to a string and key 'XP' set to an integer
    :param creature: a dictionary with key 'Attack' set to an integer
    :precondition: character must be a dictionary with key 'Name' set to a string and key 'XP' set to an integer
    :precondition: creature must be a dictionary with key 'Attack' set to an integer
    :postcondition: increase the character's XP by half the enemy's attack value plus 1

    >>> test_character = {"Name": "Monty", "XP": 0}
    >>> test_ant = {"Name": "Farmer Ant", "HP": 4, "Max HP": 4, "Attack": 2}
    >>> collect_xp(test_character, test_ant)
    [1;34mMonty[0m gains 2 XP.
    >>> test_character["XP"]
    2
    """
    colours = ansi_colours()
    xp = creature["Attack"] // 2 + 1
    character["XP"] += xp
    print(f"{colours["blue"]}{character["Name"]}{colours["end"]} gains {xp} XP.")


def answer_insect_trivia(character: dict, insect: dict, trivia_question: dict, answer_menu: dict) -> bool:
    """
    Answer the beneficial insect's trivia question.

    :param character: a valid character dictionary
    :param insect: a dictionary with the key 'Name'
    :param trivia_question: a dictionary with key 'Question' and key 'Answer'
    :param answer_menu: a dictionary with keys set to integers and values set to strings
    :precondition: character must be a valid character dictionary
    :precondition: insect must be a dictionary with the key 'Name'
    :precondition: trivia_question must be a dictionary with key 'Question' and key 'Answer'
    :precondition: answer_menu must be a dictionary with keys set to integers and values set to strings
    :postcondition: print encounter text, the trivia question and answers, check if the user guessed correctly
    :raise ValueError: if insect does not have key 'Name'
    :return: whether the trivia question was answered correctly, as a boolean
    """
    colours = ansi_colours()

    try:
        insect_name = insect["Name"]
    except KeyError:
        raise ValueError("Parameter insect has is missing 'Name' key.")

    print(f"\n{colours["bright_green"]}=== BENEFICIAL INSECT TRIVIA! ==={colours["end"]}")
    print(f"You've met a {colours["blue"]}{insect_name}{colours["end"]}!\n")

    insect_encounter_text(character)
    print_trivia_menu(trivia_question, answer_menu)
    answer = get_user_choice(answer_menu)

    if answer == trivia_question["Answer"]:
        print("\"Correct!\"")
        print(f"{colours["blue"]}{insect_name}{colours["end"]} joins you!")
        collect_xp(character, insect)
        return True

    print("\"Wrong.\"")
    print(f"{colours["blue"]}{insect_name}{colours["end"]} flies away, disappointed.")
    return False


def game():
    """
    Create game components and start game loop.

    :postcondition: game loops until character is out of HP or character defeats the Ant Queen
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
        print_board_and_status(board, character)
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
