from unittest import TestCase
from creatures_and_items import is_ant_queen_found

class TestIsAntQueenFound(TestCase):
    def test_goal_attained(self):
        character = {"X-coordinate": 4, "Y-coordinate": 4, "Current HP": 5}
        ant_queen = {"Name": "Ant Queen", "X-coordinate": 4, "Y-coordinate": 4}

        actual = is_ant_queen_found(character, ant_queen)
        self.assertTrue(actual)

    def test_goal_not_attained(self):
        character = {"X-coordinate": 3, "Y-coordinate": 4, "Current HP": 5}
        ant_queen = {"Name": "Ant Queen", "X-coordinate": 4, "Y-coordinate": 4}

        actual = is_ant_queen_found(character, ant_queen)
        self.assertFalse(actual)