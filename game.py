"""
Sam Mynott
A00542458

A simple game where a character starts in the top left room of a 2D game board and tries to reach the bottom right
room before their HP hits 0. When entering a new room, the character has a 25% chance of playing a number guessing game
with a cat. If the character loses the guessing game, they lose 1 HP.
"""

from colours import ansi_colours
from board import make_board, print_board, describe_current_location, validate_move, check_if_goal_attained
from character import (make_character, print_status, move_character, character_has_levelled, level_up_character,
                       collect_xp, choose_target)
from text import ant_attack_dialogue, aphid_encounter_text, aphid_death_verb
import random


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
        elif user_choice == 1:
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
    print(f"\t{attack_colour}{target["Name"]}{colours["end"]} loses {attack} HP.")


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
    aphids = [make_aphid() for _ in range(random.randint(2, 3))]
    attacker = choose_target(character)
    fight_round = 1

    print(f"\n\t{colours["yellow"]}=== FIGHT! ==={colours["end"]}")
    print(aphid_encounter_text())

    for aphid in aphids:
        print(f"\n\t{colours["yellow"]}ROUND {fight_round}{colours["end"]}")
        attack_target(aphid, attacker["Attack"] * character["Level"])
        print(f"\t{colours["blue"]}{attacker["Name"]}{colours["end"]} {aphid_death_verb()} an "
              f"{colours["red"]}{aphid["Name"]}{colours["end"]}.")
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
