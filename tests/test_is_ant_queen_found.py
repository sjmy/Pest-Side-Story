from unittest import TestCase
from creatures_and_items import is_ant_queen_found


class TestIsAntQueenFound(TestCase):
    def test_goal_attained(self):
        character = {"X-coordinate": 4, "Y-coordinate": 4, "Current HP": 5}
        ant_queen = {"Name": "Ant Queen", "X-coordinate": 4, "Y-coordinate": 4}

        actual = is_ant_queen_found(character, ant_queen)
        self.assertTrue(actual)

    def test_goal_not_attained_different_x(self):
        character = {"X-coordinate": 3, "Y-coordinate": 4, "Current HP": 5}
        ant_queen = {"Name": "Ant Queen", "X-coordinate": 4, "Y-coordinate": 4}

        actual = is_ant_queen_found(character, ant_queen)
        self.assertFalse(actual)

    def test_goal_not_attained_different_y(self):
        character = {"X-coordinate": 4, "Y-coordinate": 3, "Current HP": 5}
        ant_queen = {"Name": "Ant Queen", "X-coordinate": 4, "Y-coordinate": 4}

        actual = is_ant_queen_found(character, ant_queen)
        self.assertFalse(actual)

    def test_goal_not_attained_both_coordinates_different(self):
        character = {"X-coordinate": 1, "Y-coordinate": 2, "Current HP": 5}
        ant_queen = {"Name": "Ant Queen", "X-coordinate": 4, "Y-coordinate": 4}

        actual = is_ant_queen_found(character, ant_queen)
        self.assertFalse(actual)

    def test_goal_attained_at_origin(self):
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        ant_queen = {"X-coordinate": 0, "Y-coordinate": 0}

        actual = is_ant_queen_found(character, ant_queen)
        self.assertTrue(actual)

    def test_goal_attained_with_large_coordinates(self):
        character = {"X-coordinate": 9, "Y-coordinate": 9}
        ant_queen = {"X-coordinate": 9, "Y-coordinate": 9}

        actual = is_ant_queen_found(character, ant_queen)
        self.assertTrue(actual)

    def test_goal_not_attained_far_apart(self):
        character = {"X-coordinate": 0, "Y-coordinate": 0}
        ant_queen = {"X-coordinate": 9, "Y-coordinate": 9}

        actual = is_ant_queen_found(character, ant_queen)
        self.assertFalse(actual)
