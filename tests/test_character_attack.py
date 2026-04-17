from unittest import TestCase
from unittest.mock import patch
from game import character_attack


class TestCharacterAttack(TestCase):
    @patch("builtins.input", return_value="1")
    def test_character_attacks_with_fists_returns_character(self, _):
        character = {
            "Name": "Monty",
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Level": 1,
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 1,
            "Items": [],
            "Beneficial Insects": [],
        }
        creature = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5}

        attacker = character_attack(character, creature)

        self.assertIs(attacker, character)

    @patch("builtins.input", return_value="1")
    def test_character_attacks_creature_hp_reduced(self, _):
        character = {
            "Name": "Monty",
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Level": 1,
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 2,
            "Items": [],
            "Beneficial Insects": [],
        }
        creature = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5}
        original_hp = creature["HP"]

        character_attack(character, creature)

        self.assertLess(creature["HP"], original_hp)

    @patch("builtins.input", return_value="2")
    def test_item_attacks_returns_item(self, _):
        item = {"Name": "Garden Shears", "Attack": 4}
        character = {
            "Name": "Monty",
            "X-coordinate": 0,
            "Y-coordinate": 1,
            "Level": 1,
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 1,
            "Items": [item],
            "Beneficial Insects": [],
        }
        creature = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5}

        attacker = character_attack(character, creature)

        self.assertIs(attacker, item)

    @patch("builtins.input", return_value="2")
    def test_item_attack_damages_creature(self, _):
        item = {"Name": "Garden Shears", "Attack": 5}
        character = {
            "Name": "Monty",
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Level": 2,
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 1,
            "Items": [item],
            "Beneficial Insects": [],
        }
        creature = {"Name": "Farmer Ant", "HP": 10, "Max HP": 10}

        character_attack(character, creature)

        expected_damage = item["Attack"] * character["Level"] // 2
        self.assertEqual(creature["HP"], 10 - expected_damage)

    @patch("builtins.input", return_value="2")
    def test_beneficial_insect_attacks_returns_insect(self, _):
        insect = {"Name": "Ladybug", "Attack": 3, "HP": 5, "Max HP": 5}
        character = {
            "Name": "Monty",
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Level": 1,
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 1,
            "Items": [],
            "Beneficial Insects": [insect],
        }
        creature = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5}

        attacker = character_attack(character, creature)

        self.assertIs(attacker, insect)

    @patch("builtins.input", return_value="2")
    def test_beneficial_insect_attack_damages_creature(self, _):
        insect = {"Name": "Ladybug", "Attack": 2, "HP": 5, "Max HP": 5}
        character = {
            "Name": "Monty",
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Level": 3,
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 1,
            "Items": [],
            "Beneficial Insects": [insect],
        }
        creature = {"Name": "Farmer Ant", "HP": 10, "Max HP": 10}

        character_attack(character, creature)

        expected_damage = (insect["Attack"] * character["Level"]) // 2
        self.assertEqual(creature["HP"], 10 - expected_damage)

    @patch("builtins.input", return_value="1")
    def test_fists_attack_damage_based_on_level(self, _):
        character = {
            "Name": "Monty",
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Level": 3,
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 2,
            "Items": [],
            "Beneficial Insects": [],
        }
        creature = {"Name": "Farmer Ant", "HP": 20, "Max HP": 20}

        character_attack(character, creature)

        expected_damage = character["Attack"] * character["Level"]
        self.assertEqual(creature["HP"], 20 - expected_damage)

    @patch("builtins.input", return_value="1")
    def test_character_with_multiple_items_attacks_with_character(self, _):
        item1 = {"Name": "Garden Shears", "Attack": 4}
        item2 = {
            "Name": "Diatomaceous Earth",
            "Attack": 3,
            "Remaining": 3,
            "Throw": (x for x in [1]),
        }
        character = {
            "Name": "Monty",
            "X-coordinate": 0,
            "Y-coordinate": 1,
            "Level": 1,
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 1,
            "Items": [item1, item2],
            "Beneficial Insects": [],
        }
        creature = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5}

        attacker = character_attack(character, creature)

        self.assertIs(attacker, character)

    @patch("builtins.input", return_value="1")
    def test_character_with_multiple_items_and_insects_attacks_with_character(self, _):
        item = {"Name": "Garden Shears", "Attack": 5}
        insect = {"Name": "Ladybug", "Attack": 3, "HP": 5, "Max HP": 5}
        character = {
            "Name": "Monty",
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Level": 1,
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 1,
            "Items": [item],
            "Beneficial Insects": [insect],
        }
        creature = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5}

        attacker = character_attack(character, creature)

        self.assertIs(attacker, character)

    @patch("builtins.input", return_value="3")
    def test_second_item_attacks_returns_correct_item(self, _):
        item1 = {"Name": "Garden Shears", "Attack": 5}
        item2 = {
            "Name": "Diatomaceous Earth",
            "Attack": 3,
            "Remaining": 2,
            "Throw": (x for x in [1]),
        }
        character = {
            "Name": "Monty",
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Level": 1,
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 1,
            "Items": [item1, item2],
            "Beneficial Insects": [],
        }
        creature = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5}

        attacker = character_attack(character, creature)

        self.assertIs(attacker, item2)

    @patch("builtins.input", return_value="1")
    def test_creature_hp_can_go_negative(self, _):
        character = {
            "Name": "Monty",
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Level": 1,
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 10,
            "Items": [],
            "Beneficial Insects": [],
        }
        creature = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5}

        character_attack(character, creature)

        self.assertLess(creature["HP"], 0)

    @patch("builtins.input", return_value="2")
    def test_item_attack_returns_correct_type(self, _):
        item = {"Name": "Garden Shears", "Attack": 5}
        character = {
            "Name": "Monty",
            "X-coordinate": 0,
            "Y-coordinate": 0,
            "Level": 1,
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 1,
            "Items": [item],
            "Beneficial Insects": [],
        }
        creature = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5}

        attacker = character_attack(character, creature)

        self.assertIsInstance(attacker, dict)
