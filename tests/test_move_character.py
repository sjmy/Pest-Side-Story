from unittest import TestCase
from game import move_character

class TestMoveCharacter(TestCase):

    def test_move_north(self):
        character = {"X-coordinate": 1, "Y-coordinate": 0, "Current HP": 5}
        direction = "North"
        move_character(character, direction)

        expected = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
        self.assertEqual(expected, character)

    def test_move_south(self):
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
        direction = "South"
        move_character(character, direction)

        expected = {"X-coordinate": 1, "Y-coordinate": 0, "Current HP": 5}
        self.assertEqual(expected, character)

    def test_move_east(self):
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
        direction = "East"
        move_character(character, direction)

        expected = {"X-coordinate": 0, "Y-coordinate": 1, "Current HP": 5}
        self.assertEqual(expected, character)

    def test_move_west(self):
        character = {"X-coordinate": 0, "Y-coordinate": 1, "Current HP": 5}
        direction = "West"
        move_character(character, direction)

        expected = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
        self.assertEqual(expected, character)

    def test_direction_string_is_not_cardinal_direction(self):
        with self.assertRaises(ValueError):
            character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
            direction = "Down"
            move_character(character, direction)