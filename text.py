"""
Sam Mynott
A00542458

Text module containing functions related to the choosing and printing game text.
"""

from colours import ansi_colours
import random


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


def aphid_encounter_text() -> str:
    """
    Choose a random string to display when encountering an aphid.

    :postcondition: randomly choose a string from a list
    :return: a string
    """
    colours = ansi_colours()
    encounter_text = [f"\tThe {colours["red"]}Aphids{colours["end"]} sit there like idiots, completely unaware of "
                      f"their surroundings.",
                      f"\tThe annoying {colours["red"]}Aphids{colours["end"]} mindlessly ruin "
                      f"the gardener's hard work.",
                      f"\tThe {colours["red"]}Aphids{colours["end"]} stare into the void without a thought in their "
                      f"useless brains.",
                      f"\tThe annoying {colours["red"]}Aphids{colours["end"]} mindlessly ruin the gardener's hard "
                      f"work.",
                      f"\tThe dumb {colours["red"]}Aphids{colours["end"]} just sit there, eating and excreting.",
                      f"\tThe {colours["red"]}Aphids{colours["end"]} slowly suck the life from the beautiful plant. "
                      f"Are they evil?",
                      f"\tThe{colours["red"]}Aphids{colours["end"]} just lay there, annoying you."]
    return random.choice(encounter_text)


def aphid_death_verb() -> str:
    """
    Choose a random verb for the death of an aphid.

    :postcondition: randomly choose a verb string from a list
    :return: a verb, as a string
    """
    verbs = ["kills", "slays", "murders", "destroys", "slaughters", "butchers", "crushes", "pulverizes", "smashes",
             "smushes", "squishes", "obliterates"]
    return random.choice(verbs)