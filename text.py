"""
Sam Mynott
A00542458

Text module containing functions related to the choosing and printing game text.
"""

from colours import ansi_colours
import random, time


def ant_encounter_text(ant: dict):
    """

    :param ant:
    :return:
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

    :param ant: a dictionary with key 'Name'
    :precondition: ant must be a dictionary with key 'Name'
    :postcondition: select a string of dialogue based on the type of the ant
    :return: a string of dialogue based on the type of the ant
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

    :postcondition: randomly choose a string from a list
    :return: a string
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

    :param character:
    :return:
    """
    colours = ansi_colours()
    encounter_text = [f"\"Hi {colours["blue"]}{character["Name"]}{colours["end"]}! Answer my trivia question and I'll "
                      f"join you in your quest to defeat the {colours["red"]}Ants{colours["end"]}.\"",
                      f"\"{colours["blue"]}{character["Name"]}{colours["end"]}! I have a question for you.\"",
                      f"\"Ok {colours["blue"]}{character["Name"]}{colours["end"]}, get this right and I'll join you!\"",
                      f"\"Get ready {colours["blue"]}{character["Name"]}{colours["end"]}, pop culture trivia question "
                      f"coming up!\"",
                      f"\"Hey {colours["blue"]}{character["Name"]}{colours["end"]}, quick question.\"",
                      f"\"I'm not sure why, but I have a sudden urge to ask you a pop culture trivia question before "
                      f"I join you on your quest.\"",
                      f"\"I finally found you, {colours["blue"]}{character["Name"]}{colours["end"]}! I need to ask you "
                      f"something very important.\"",
                      ]
    print(random.choice(encounter_text))


def start_game():
    """

    :return:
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

    :param character:
    :return:
    """
    colours = ansi_colours()
    name = character["Name"]
    print(f"\n\"Ok, listen up {colours["blue"]}{name}{colours["end"]}. You've been shrunken down to our size to help "
          f"us fight an {colours["red"]}Aphid{colours["end"]} infestation in your garden.\"\n\"They're being farmed by "
          f"the {colours["red"]}Ants{colours["end"]}, led by the evil {colours["bright_magenta"]}Ant Queen"
          f"{colours["end"]}.\"\n\"Rumour has it she lives {colours["bright_magenta"]}somewhere along the south wall"
          f"{colours["end"]} of the garden.\"\n")
    input("Press ENTER")
    print(f"\n\"{colours["blue"]}{name}{colours["end"]}, your task is to defeat the {colours["bright_magenta"]}Ant "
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

    :return:
    """
    colours = ansi_colours()
    title = f"""{colours["green"]}                                             ▄▄         ▄▄              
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