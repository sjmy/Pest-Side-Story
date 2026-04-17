"""
Sam Mynott
A00542458

Text module containing functions related to the choosing and printing game text.
"""

from collections.abc import Generator
from colours import ansi_colours
import random, time


def ant_encounter_text(ant: dict):
    """
    Print a random encounter text and dialogue text based on the ant type.

    :param ant: a dictionary with key 'Name' set to 'Farmer Ant', 'Soldier Ant, 'Queen's Guard Ant', or 'Ant Queen'
    :precondition: any must be a dictionary with key 'Name' set to 'Farmer Ant', 'Soldier Ant, 'Queen's Guard Ant', or
                   'Ant Queen'
    :postcondition: print a random string from encounter_text and encounter_dialogue based on the ant type
    """
    colours = ansi_colours()
    ant_type = ant.get("Name", "Farmer Ant")

    encounter_text = {
        "Farmer Ant": [
            f"The {colours["red"]}{ant_type}{colours["end"]} notices your presence and scurries towards you for "
            f"inspection.\n",
            f"The {colours["red"]}{ant_type}{colours["end"]} saunters over and looks at you curiously.\n"],
        "Soldier Ant": [
            f"The {colours["red"]}{ant_type}{colours["end"]} marches towards you at an unsettling pace.\n",
            f"The {colours["red"]}{ant_type}{colours["end"]} advances toward you with purpose.\n"],
        "Queen's Guard Ant": [
            f"The {colours["red"]}{ant_type}{colours["end"]} has been waiting for you.\n",
            f"The {colours["red"]}{ant_type}{colours["end"]} stops you in your tracks and looks at you with vacant "
            f"eyes.\n"],
        "Ant Queen": [
            f"The {colours["red"]}{ant_type}{colours["end"]} towers above you and flaps her giant wings. She is not "
            f"happy.\n",
            f"The {colours["red"]}{ant_type}{colours["end"]} raises her head and spreads her wings. She is much bigger "
            f"than the other ants.\n"]
    }

    encounter_dialogue = {
        "Farmer Ant": [
            f"\"Hey! You're not supposed to be here!\" the {colours["red"]}{ant_type}{colours["end"]} yelps. \"This "
            f"is a legitimate operation! Leave us alone!\"",
            f"\"Just let us farm the honeydew in peace!\" the {colours["red"]}{ant_type}{colours["end"]} pleads. "
            f"\"I don't care if it comes out of aphid butts. It's delicious!\""],
        "Soldier Ant": [
            f"\"Stop right there!\" the {colours["red"]}{ant_type}{colours["end"]} barks. \"You're the one "
            f"harassing our farmers, aren't you?\"",
            f"\"APHID KILLER!\" shouts the {colours["red"]}{ant_type}{colours["end"]}. \"That's the aphid killer! "
            f"Attack!!\""],
        "Queen's Guard Ant": [
            f"\"For the Queen!\" the {colours["red"]}{ant_type}{colours["end"]} squeals as it charges towards you.",
            f"The {colours["red"]}{ant_type}{colours["end"]} stares at you."],
        "Ant Queen": [
            f"\"How dare you slay our precious honeydew poopers!\" the {colours["red"]}{ant_type}{colours["end"]} "
            f"booms. \"So much delicious nutrition, gone forever.\"",
            f"\"Ugh! Dummies! Do I have to do everything myself?\" the {colours["red"]}{ant_type}{colours["end"]} "
            f"rolls her eyes and advances towards you."]
    }

    print(random.choice(encounter_text[ant_type]))
    print(random.choice(encounter_dialogue[ant_type]))


def ant_attack_dialogue(ant: dict):
    """
    Choose and print attack dialogue based on the type of ant.

    :param ant: a dictionary with key 'Name' set to 'Farmer Ant', 'Soldier Ant, 'Queen's Guard Ant', or 'Ant Queen'
    :precondition: ant must be a dictionary with key 'Name' set to 'Farmer Ant', 'Soldier Ant, 'Queen's Guard Ant', or
                   'Ant Queen'
    :postcondition: print a random string of dialogue based on the type of the ant
    """
    colours = ansi_colours()
    ant_type = ant.get("Name")
    farmer_ant_dialogue = [
        "\"I'm just a farmer, I didn't sign up for this!\"",
        "\"I'm telling! Mom!!\"",
        "\"My precious honeydew! My sweet, sweet aphid poop!\""
    ]
    soldier_ant_dialogue = [
        f"\"I'm doing my part!\" the {colours["red"]}{ant_type}{colours["end"]} obediently shouts.",
        f"\"Back off! Get your own aphid poop!\" the {colours["red"]}{ant_type}{colours["end"]} barks.",
        f"\"This is why I joined the army!\" the {colours["red"]}{ant_type}{colours["end"]} squeals in delight."
    ]
    queens_guard_ant_dialogue = [
        f"\"The Queen must be protected at all costs!\" the {colours["red"]}{ant_type}{colours["end"]} bellows.",
        f"\"For the Queen!\" the {colours["red"]}{ant_type}{colours["end"]} roars.",
        f"\"Long live the Queen!\" the {colours["red"]}{ant_type}{colours["end"]} howls."
    ]
    ant_queen_dialogue = [
        f"\"Don't stop me now!\" the {colours["red"]}{ant_type}{colours["end"]} yells.",
        f"\"Under pressure!\" the {colours["red"]}{ant_type}{colours["end"]} chants.",
        f"\"We are the champions!\" the {colours["red"]}{ant_type}{colours["end"]} croons.",
        f"\"Another one bites the dust!\" the {colours["red"]}{ant_type}{colours["end"]} taunts.",
        f"\"I'm a killer queen!\" the {colours["red"]}{ant_type}{colours["end"]} shouts egotistically.",
        f"\"We will rock you!\" the {colours["red"]}{ant_type}{colours["end"]} belts.",
        f"\"I want to break free!\" the {colours["red"]}{ant_type}{colours["end"]} pleads."
    ]

    if ant_type == "Farmer Ant":
        print(random.choice(farmer_ant_dialogue),
              f"The {colours["red"]}{ant_type}{colours["end"]} cowers and runs away.\n",
              end="")
    if ant_type == "Soldier Ant":
        print(random.choice(soldier_ant_dialogue))
    if ant_type == "Queen's Guard Ant":
        print(random.choice(queens_guard_ant_dialogue))
    if ant_type == "Ant Queen":
        print(random.choice(ant_queen_dialogue))


def aphid_encounter_text():
    """
    Choose and print a random string to display when encountering an aphid.

    :postcondition: print a random string from encounter_text
    """
    colours = ansi_colours()
    encounter_text = [f"The {colours["red"]}Aphids{colours["end"]} sit there like idiots, completely unaware of "
                      f"their surroundings.",
                      f"The annoying {colours["red"]}Aphids{colours["end"]} mindlessly ruin "
                      f"the gardener's hard work.",
                      f"The {colours["red"]}Aphids{colours["end"]} stare into the void without a thought in their "
                      f"useless brains.",
                      f"The annoying {colours["red"]}Aphids{colours["end"]} mindlessly ruin the gardener's hard "
                      f"work.",
                      f"The dumb {colours["red"]}Aphids{colours["end"]} just sit there, eating and excreting.",
                      f"The {colours["red"]}Aphids{colours["end"]} slowly suck the life from the beautiful plant. "
                      f"Are they evil?",
                      f"The {colours["red"]}Aphids{colours["end"]} just lay there, annoying you."]
    print(random.choice(encounter_text))


def aphid_death_verb() -> str:
    """
    Choose a random verb for the death of an aphid.

    :postcondition: randomly choose a verb string from a list
    :return: a verb, as a string
    """
    verbs = ["kills", "slays", "murders", "destroys", "slaughters", "butchers", "crushes", "pulverizes", "smashes",
             "smushes", "squishes", "obliterates"]
    return random.choice(verbs)


def insect_encounter_text(character: dict):
    """
    Choose and print a random string to display when encountering an insect.

    :param character: a dictionary with key 'Name'
    :precondition: character must be a dictionary with key 'Name'
    :postcondition: print a random string from encounter_text
    :raises ValueError: if character is missing key 'Name'
    """
    colours = ansi_colours()

    try:
        name = character["Name"]
    except KeyError:
        raise ValueError("Parameter character is missing key 'Name'.")

    encounter_text = [f"\"Hi {colours["blue"]}{name}{colours["end"]}! Answer my trivia question and I'll "
                      f"join you in your quest to defeat the {colours["red"]}Ants{colours["end"]}.\"",
                      f"\"{colours["blue"]}{name}{colours["end"]}! I have a question for you.\"",
                      f"\"Ok {colours["blue"]}{name}{colours["end"]}, get this right and I'll join you!\"",
                      f"\"Get ready {colours["blue"]}{name}{colours["end"]}, pop culture trivia question coming up!\"",
                      f"\"Hey {colours["blue"]}{name}{colours["end"]}, quick question.\"",
                      f"\"I'm not sure why, but I have a sudden urge to ask you a pop culture trivia question before "
                      f"I join you on your quest.\"",
                      f"\"I finally found you, {colours["blue"]}{name}{colours["end"]}! I need to ask you something "
                      f"very important.\""]
    print(random.choice(encounter_text))


def get_trivia_questions() -> Generator[tuple[dict, dict]]:
    """
    Create a generator that yields a tuple of two dictionaries where the first is a trivia question with the answer and
    the second are the answer choices.

    :postcondition: construct a list of tuples with two dictionaries each where the first dictionary has the keys
                    'Question' and 'Answer' with values as the trivia question and answer as strings, and the second
                    dictionary has keys 1, 2, and 3 with values as answer choices, shuffle the list and yield one tuple
                    at a time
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


def get_directions_menu() -> dict:
    """
    Build a menu of cardinal directions as a numbered dictionary.

    :postcondition: build a dictionary with key 1 set to 'North', 2 set to 'South', 3 set to 'East', and 4 set to 'West'
    :return: a dictionary with key 1 set to 'North', 2 set to 'South', 3 set to 'East', and 4 set to 'West'
    """
    directions_menu = {1: "North", 2: "South", 3: "East", 4: "West"}
    return directions_menu


def get_attack_menu(character: dict) -> dict:
    """
    Build a menu of items and beneficial insects available in character.

    :param character: a dictionary with key 'Items' set to a list and 'Beneficial Insects' set to a list
    :precondition: character must be a dictionary with key 'Items' set to a list and 'Beneficial Insects' set to a list
    :postcondition: build a dictionary with integers as keys starting at 1, and the values are every item and beneficial
                    insect in the character dictionary
    :return: a dictionary with integers as keys starting at 1, and the values are every item and beneficial
                    insect in the character dictionary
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


def print_directions_menu(menu: dict):
    """
    Print the directions menu with a prompt.

    :param menu: a dictionary
    :precondition: menu must be a dictionary
    :postcondition: print the prompt and the items in the directions menu
    """
    print("\nWhere would you like to go?\n")
    for menu_number, direction in menu.items():
        print(f"\t{menu_number}. {direction}")


def print_attack_menu(menu: dict):
    """
    Print the attack menu with a prompt.

    :param menu: a dictionary
    :precondition: menu must be a dictionary
    :postcondition: print the prompt and the items in the attack menu
    """
    print("Choose attack:\n")
    for menu_number, option in menu.items():
        if menu_number == 1:
            print(f"\t{menu_number}. Use Fists")
            continue
        print(f"\t{menu_number}. {option["Name"]} Attack")


def print_trivia_menu(trivia_question: dict, answer_menu: dict):
    """
    Print the trivia question and answer options.

    :param trivia_question: a dictionary with key 'Question'
    :param answer_menu: a dictionary
    :precondition: trivia_question must be a dictionary with key 'Question'
    :precondition: answer_menu must be a dictionary
    :postcondition: print the trivia question and the items in answer_menu
    """
    print(f"\n{trivia_question["Question"]}\n")
    for menu_number, answer_option in answer_menu.items():
        print(f"\t{menu_number}. {answer_option}")


def start_game():
    """
    Print introductory text.

    :postcondition: print introductory text to set the scene
    """
    colours = ansi_colours()
    time.sleep(1)
    print("\"Hey! Wake up! We need your help!\"\n")
    input("Press ENTER")
    print(f"\nYou open your eyes.\nYou're cold, wet, and muddy.\nYou're laying in dirt, but the sun is shining down on "
          f"you through the leaves of a huge, strange looking tree.\n\nIs it a tree? Where are you?\n")
    input("Press ENTER")
    print(f"\n\"Is that {colours["bright_green"]}broccoli{colours["end"]}?\" you wonder aloud.\n")
    print(f"\"Yes!\" A voice murmurs to your left. You look to see a giant {colours["blue"]}Earthworm{colours["end"]}!")
    print(f"\"I can't see your expression but I assume you're shocked. It's normal. Let's move past it,\" "
          f"the {colours["blue"]}Earthworm{colours["end"]} states matter-of-factly.\n")


def get_game_rules(character: dict):
    """
    Print the game rules dialogue.

    :param character: a dictionary with key 'Name'
    :precondition: character must be a dictionary with key 'Name'
    :postcondition: print the game rules dialogue
    """
    colours = ansi_colours()
    name = character.get("Name", "Player")
    print(f"\n\"Ok, listen up {colours["blue"]}{name}{colours["end"]}. You've been shrunken down to our size to help "
          f"us fight an {colours["red"]}Aphid{colours["end"]} infestation in your garden.\"\n\"They're being farmed by "
          f"the {colours["red"]}Ants{colours["end"]}, led by the evil {colours["bright_magenta"]}Ant Queen"
          f"{colours["end"]}.\"\n\"Rumour has it she lives {colours["bright_magenta"]}somewhere along the south wall"
          f"{colours["end"]} of the garden.\"\n")
    input("Press ENTER")
    print(f"\n\"{colours["blue"]}{name}{colours["end"]}, your task is to defeat the {colours["red"]}Ant "
          f"Queen{colours["end"]}.\"\n\"Kill {colours["red"]}Aphids{colours["end"]} and {colours["red"]}Ants"
          f"{colours["end"]} along the way using whatever you can find.\"\n\"You might bump into some of my "
          f"{colours["blue"]}Beneficial Insect Friends{colours["end"]}.\"\n\"They're really into pop culture trivia, "
          f"but they'll help you if you get their questions correct.\"\n"
          f"\n\"That's all you need to know!\" The {colours["blue"]}Earthworm{colours["end"]} burrows into the soil and"
          f" disappears.\n")
    input("Press ENTER")
    print(f"\n{colours["bright_cyan"]}WELCOME TO{colours["end"]}\n")


def get_title():
    """
    Print the Pest Side Story title.

    :postcondition: print the Pest Side Story in green
    """
    colours = ansi_colours()
    title = f"""{colours["green"]}                                                 ▄▄         ▄▄              
    ▀███▀▀▀██▄                 ██       ▄█▀▀▀█▄█ ██       ▀███              ▄█▀▀▀█▄█ ██                              
      ██   ▀██▄                ██      ▄██    ▀█            ██             ▄██    ▀█ ██                              
      ██   ▄██  ▄▄█▀██ ▄██▀████████    ▀███▄   ▀███    ▄█▀▀███   ▄▄█▀██    ▀███▄   ██████  ▄██▀██▄▀███▄███▀██▀   ▀██▀
      ███████  ▄█▀   ████   ▀▀ ██        ▀█████▄ ██  ▄██    ██  ▄█▀   ██     ▀█████▄ ██   ██▀   ▀██ ██▀ ▀▀  ██   ▄█  
      ██       ██▀▀▀▀▀▀▀█████▄ ██      ▄     ▀██ ██  ███    ██  ██▀▀▀▀▀▀   ▄     ▀██ ██   ██     ██ ██       ██ ▄█   
      ██       ██▄    ▄█▄   ██ ██      ██     ██ ██  ▀██    ██  ██▄    ▄   ██     ██ ██   ██▄   ▄██ ██        ███    
    ▄████▄      ▀█████▀██████▀ ▀████   █▀█████▀▄████▄ ▀████▀███▄ ▀█████▀   █▀█████▀  ▀████ ▀█████▀▄████▄      ▄█     
                                                                                                            ▄█       
                                                                                                          ██▀        
    {colours["end"]}"""
    print(title)
    input("Press ENTER\n")