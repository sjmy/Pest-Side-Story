from unittest import TestCase
from game import check_if_goal_attained

class TestCheckIfGoalAttained(TestCase):
    def test_goal_attained(self):
        rows = 5
        columns = 5
        character = {"X-coordinate": 4, "Y-coordinate": 4, "Current HP": 5}

        actual = check_if_goal_attained(rows, columns, character)
        self.assertTrue(actual)

    def test_goal_not_attained(self):
        rows = 5
        columns = 5
        character = {"X-coordinate": 3, "Y-coordinate": 4, "Current HP": 5}

        actual = check_if_goal_attained(rows, columns, character)
        self.assertFalse(actual)