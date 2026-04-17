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

    def test_level_1_border_blocks_move_past_row_3(self):
        board = {(3, 0): "Room A", (4, 0): "Room B", "Level 1 Border": False,
                 "Level 2 Border": False}
        character = {"X-coordinate": 3, "Y-coordinate": 0, "Current HP": 5, "Level": 1}
        direction = "South"

        actual = validate_move(board, character, direction)
        self.assertFalse(actual)
        self.assertTrue(board["Level 1 Border"])

    def test_level_1_border_allows_move_at_row_3(self):
        board = {(3, 0): "Room A", (3, 1): "Room B", "Level 1 Border": False,
                 "Level 2 Border": False}
        character = {"X-coordinate": 3, "Y-coordinate": 0, "Current HP": 5, "Level": 1}
        direction = "East"

        actual = validate_move(board, character, direction)
        self.assertTrue(actual)

    def test_level_1_character_can_move_north_from_border(self):
        board = {(2, 0): "Room A", (3, 0): "Room B", "Level 1 Border": False,
                 "Level 2 Border": False}
        character = {"X-coordinate": 3, "Y-coordinate": 0, "Current HP": 5, "Level": 1}
        direction = "North"

        actual = validate_move(board, character, direction)
        self.assertTrue(actual)

    def test_level_2_border_blocks_move_past_row_6(self):
        board = {(6, 0): "Room A", (7, 0): "Room B", "Level 1 Border": False,
                 "Level 2 Border": False}
        character = {"X-coordinate": 6, "Y-coordinate": 0, "Current HP": 5, "Level": 2}
        direction = "South"

        actual = validate_move(board, character, direction)
        self.assertFalse(actual)
        self.assertTrue(board["Level 2 Border"])

    def test_level_2_border_allows_move_at_row_6(self):
        board = {(6, 0): "Room A", (6, 1): "Room B", "Level 1 Border": False,
                 "Level 2 Border": False}
        character = {"X-coordinate": 6, "Y-coordinate": 0, "Current HP": 5, "Level": 2}
        direction = "East"

        actual = validate_move(board, character, direction)
        self.assertTrue(actual)

    def test_level_2_character_can_move_north_from_border(self):
        board = {(5, 0): "Room A", (6, 0): "Room B", "Level 1 Border": False,
                 "Level 2 Border": False}
        character = {"X-coordinate": 6, "Y-coordinate": 0, "Current HP": 5, "Level": 2}
        direction = "North"

        actual = validate_move(board, character, direction)
        self.assertTrue(actual)

    def test_level_1_border_cleared_for_level_2_character(self):
        board = {(0, 0): "Room A", (0, 1): "Room B", "Level 1 Border": True,
                 "Level 2 Border": False}
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5, "Level": 2}
        direction = "East"

        validate_move(board, character, direction)
        self.assertFalse(board["Level 1 Border"])

    def test_both_borders_cleared_for_level_3_character(self):
        board = {(0, 0): "Room A", (0, 1): "Room B", "Level 1 Border": True,
                 "Level 2 Border": True}
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5, "Level": 3}
        direction = "East"

        validate_move(board, character, direction)
        self.assertFalse(board["Level 1 Border"])
        self.assertFalse(board["Level 2 Border"])

    def test_level_3_character_can_move_past_level_2_border(self):
        board = {(6, 0): "Room A", (7, 0): "Room B", "Level 1 Border": False,
                 "Level 2 Border": False}
        character = {"X-coordinate": 6, "Y-coordinate": 0, "Current HP": 5, "Level": 3}
        direction = "South"

        actual = validate_move(board, character, direction)
        self.assertTrue(actual)
