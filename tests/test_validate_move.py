from unittest import TestCase
from board import validate_move


class TestValidateMove(TestCase):
    def test_move_north_allowed(self):
        board = {(0, 0): "Room A", (0, 1): "Room B", (1, 0): "Room C", (1, 1): "Room D", "Level 1 Border": False,
                 "Level 2 Border": False}
        character = {"X-coordinate": 1, "Y-coordinate": 1, "Current HP": 5, "Level": 1}
        direction = "North"

        actual = validate_move(board, character, direction)
        self.assertTrue(actual)

    def test_move_north_blocked(self):
        board = {(0, 0): "Room A", (0, 1): "Room B", (1, 0): "Room C", (1, 1): "Room D", "Level 1 Border": False,
                 "Level 2 Border": False}
        character = {"X-coordinate": 0, "Y-coordinate": 1, "Current HP": 5, "Level": 1}
        direction = "North"

        actual = validate_move(board, character, direction)
        self.assertFalse(actual)

    def test_move_south_allowed(self):
        board = {(0, 0): "Room A", (0, 1): "Room B", (1, 0): "Room C", (1, 1): "Room D", "Level 1 Border": False,
                 "Level 2 Border": False}
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5, "Level": 1}
        direction = "South"

        actual = validate_move(board, character, direction)
        self.assertTrue(actual)

    def test_move_south_blocked(self):
        board = {(0, 0): "Room A", (0, 1): "Room B", (1, 0): "Room C", (1, 1): "Room D", "Level 1 Border": False,
                 "Level 2 Border": False}
        character = {"X-coordinate": 1, "Y-coordinate": 0, "Current HP": 5, "Level": 1}
        direction = "South"

        actual = validate_move(board, character, direction)
        self.assertFalse(actual)

    def test_move_east_allowed(self):
        board = {(0, 0): "Room A", (0, 1): "Room B", (1, 0): "Room C", (1, 1): "Room D", "Level 1 Border": True,
                 "Level 2 Border": False}
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5, "Level": 1}
        direction = "East"

        actual = validate_move(board, character, direction)
        self.assertTrue(actual)

    def test_move_east_blocked(self):
        board = {(0, 0): "Room A", (0, 1): "Room B", (1, 0): "Room C", (1, 1): "Room D", "Level 1 Border": False,
                 "Level 2 Border": True}
        character = {"X-coordinate": 0, "Y-coordinate": 1, "Current HP": 5, "Level": 1}
        direction = "East"

        actual = validate_move(board, character, direction)
        self.assertFalse(actual)

    def test_move_west_allowed(self):
        board = {(0, 0): "Room A", (0, 1): "Room B", (1, 0): "Room C", (1, 1): "Room D", "Level 1 Border": True,
                 "Level 2 Border": False}
        character = {"X-coordinate": 0, "Y-coordinate": 1, "Current HP": 5, "Level": 1}
        direction = "West"

        actual = validate_move(board, character, direction)
        self.assertTrue(actual)

    def test_move_west_blocked(self):
        board = {(0, 0): "Room A", (0, 1): "Room B", (1, 0): "Room C", (1, 1): "Room D", "Level 1 Border": False,
                 "Level 2 Border": True}
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5, "Level": 1}
        direction = "West"

        actual = validate_move(board, character, direction)
        self.assertFalse(actual)

    def test_direction_lowercase_returns_false(self):
        board = {(0, 0): "Room A", (0, 1): "Room B", (1, 0): "Room C", (1, 1): "Room D", "Level 1 Border": True,
                 "Level 2 Border": True}
        character = {"X-coordinate": 0, "Y-coordinate": 1, "Current HP": 5, "Level": 1}
        direction = "south"

        actual = validate_move(board, character, direction)
        self.assertFalse(actual)

    def test_invalid_direction_type_returns_false(self):
        board = {(0, 0): "Room A", (0, 1): "Room B", (1, 0): "Room C", (1, 1): "Room X", "Level 1 Border": True,
                 "Level 2 Border": True}
        character = {"X-coordinate": 0, "Y-coordinate": 1, "Current HP": 5, "Level": 1}
        direction = 17

        actual = validate_move(board, character, direction)
        self.assertFalse(actual)
