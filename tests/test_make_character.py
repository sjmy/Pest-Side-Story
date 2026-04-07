from unittest import TestCase
from game import make_character


class TestMakeCharacter(TestCase):
    def test_make_character_type(self):
        name = "Monty"
        character = make_character(name)
        self.assertIsInstance(character, dict)

    def test_make_character_keys(self):
        name = "Monty"
        character = make_character(name)

        self.assertIn("Name", character)
        self.assertIn("X-coordinate", character)
        self.assertIn("Y-coordinate", character)
        self.assertIn("Level", character)
        self.assertIn("HP", character)
        self.assertIn("Max HP", character)
        self.assertIn("Items", character)
        self.assertIn("Beneficial Insects", character)

    def test_make_character_name(self):
        name = "Monty"
        character = make_character(name)

        expected_name = "Monty"
        actual_name = character["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_make_character_coordinates(self):
        name = "Monty"
        character = make_character(name)

        expected_x_coordinate = 0
        expected_y_coordinate = 0
        actual_x_coordinate = character["X-coordinate"]
        actual_y_coordinate = character["Y-coordinate"]
        self.assertEqual(expected_x_coordinate, actual_x_coordinate)
        self.assertEqual(expected_y_coordinate, actual_y_coordinate)

    def test_make_character_level(self):
        name = "Monty"
        character = make_character(name)

        expected_level = 1
        actual_level = character["Level"]
        self.assertEqual(expected_level, actual_level)

    def test_make_character_hp(self):
        name = "Monty"
        character = make_character(name)

        expected_hp = 10
        actual_hp = character["HP"]
        self.assertEqual(expected_hp, actual_hp)

    def test_make_character_max_hp(self):
        name = "Monty"
        character = make_character(name)

        expected_max_hp = 10
        actual_max_hp = character["Max HP"]
        self.assertEqual(expected_max_hp, actual_max_hp)

    def test_make_character_items(self):
        name = "Monty"
        character = make_character(name)

        expected_items = []
        actual_items = character["Items"]
        self.assertEqual(expected_items, actual_items)

    def test_make_character_beneficial_insects(self):
        name = "Monty"
        character = make_character(name)

        expected_beneficial_insects = []
        actual_beneficial_insects = character["Beneficial Insects"]
        self.assertEqual(expected_beneficial_insects, actual_beneficial_insects)

    def test_make_character_returns_new_instance(self):
        name = "Monty"
        character_a = make_character(name)
        character_b = make_character(name)
        self.assertIsNot(character_a, character_b)
