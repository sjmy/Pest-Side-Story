"""
Sam Mynott
A00542458

Text module containing functions related to the choosing and printing game text.
"""

from colours import ansi_colours
import random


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
            f"\"Hey! You're not supposed to be here!\", the {colours["red"]}{ant_type}{colours["end"]} yelps. \"This "
            f"is a legitimate operation! Leave us alone!\"",
            f"\"Just let us farm the honeydew in peace!\", the {colours["red"]}{ant_type}{colours["end"]} pleads. "
            f"\"I don't care if it comes out of aphid butts. It's delicious!\""],
        "Soldier Ant": [
            f"\"Stop right there!\", the {colours["red"]}{ant_type}{colours["end"]} barks. \"You're the one "
            f"harassing our farmers, aren't you?\"",
            f"\"APHID KILLER!\", shouts the {colours["red"]}{ant_type}{colours["end"]}. \"That's the aphid killer! "
            f"Attack!!\""],
        "Queen's Guard Ant": [
            f"\"For the Queen!\", the {colours["red"]}{ant_type}{colours["end"]} squeals as it charges towards you.",
            f"The {colours["red"]}{ant_type}{colours["end"]} stares at you."],
        "Ant Queen": [
            f"\"How dare you slay our precious honeydew poopers!\", the {colours["red"]}{ant_type}{colours["end"]} "
            f"booms. \"So much delicious nutrition, gone forever.\"",
            f"\"Ugh! Dummies! Do I have to do everything myself?\", the {colours["red"]}{ant_type}{colours["end"]} "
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
        "\"I'm doing my part!\"",
        "\"Back off! Get your own aphid poop!\"",
        "\"This is why I joined the army!\""
    ]
    queens_guard_ant_dialogue = [
        "\"The Queen must be protected at all costs.\"",
        "\"For the Queen!\"",
        "\"Long live the Queen!\""
    ]
    ant_queen_dialogue = [
        "\"Don't stop me now!\"",
        "\"Under pressure!\"",
        "\"We are the champions!\"",
        "\"Another one bites the dust!\"",
        "\"I'm a killer queen!\"",
        "\"We will rock you!\"",
        "\"I want to break free!\""
    ]

    if ant_type == "Farmer Ant":
        print(random.choice(farmer_ant_dialogue),
              f"The {colours["red"]}{ant_type}{colours["end"]} cowers and runs away.\n",
              end="")
    if ant_type == "Soldier Ant":
        print(random.choice(soldier_ant_dialogue), end="")
    if ant_type == "Queen's Guard Ant":
        print(random.choice(queens_guard_ant_dialogue), end="")
    if ant_type == "Ant Queen":
        print(random.choice(ant_queen_dialogue), end="")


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