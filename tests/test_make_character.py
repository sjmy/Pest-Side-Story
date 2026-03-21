from unittest import TestCase
from game import make_character


class TestMakeCharacter(TestCase):
    def test_character_type(self):
        character = make_character()
        self.assertIsInstance(character, dict)

    def test_character_keys(self):
        character = make_character()
        self.assertIn("X-coordinate", character)
        self.assertIn("Y-coordinate", character)
        self.assertIn("Current HP", character)

    def test_character_values(self):
        character = make_character()

        expected_x_coordinate = 0
        expected_y_coordinate = 0
        expected_hp = 5
        actual_x_coordinate = character["X-coordinate"]
        actual_y_coordinate = character["Y-coordinate"]
        actual_hp = character["Current HP"]

        self.assertEqual(expected_x_coordinate, actual_x_coordinate)
        self.assertEqual(expected_y_coordinate, actual_y_coordinate)
        self.assertEqual(expected_hp, actual_hp)

    def test_make_character_returns_new_instance(self):
        character_a = make_character()
        character_b = make_character()
        self.assertIsNot(character_a, character_b)
