from unittest import TestCase
from game import make_board


class TestMakeBoard(TestCase):
    def test_rows_value_error(self):
        with self.assertRaises(ValueError):
            rows = "two"
            columns = 2
            make_board(rows, columns)

    def test_columns_value_error(self):
        with self.assertRaises(ValueError):
            rows = 3
            columns = "three"
            make_board(rows, columns)

    def test_rows_zero_value_error(self):
        with self.assertRaises(ValueError):
            rows = 0
            columns = 5
            make_board(rows, columns)

    def test_columns_zero_value_error(self):
        with self.assertRaises(ValueError):
            rows = 5
            columns = 0
            make_board(rows, columns)

    def test_rows_negative_value_error(self):
        with self.assertRaises(ValueError):
            rows = -4
            columns = 5
            make_board(rows, columns)

    def test_columns_negative_value_error(self):
        with self.assertRaises(ValueError):
            rows = 5
            columns = -4
            make_board(rows, columns)

    def test_board_type(self):
        rows = 3
        columns = 4
        board = make_board(rows, columns)
        self.assertIsInstance(board, dict)

    def test_board_size(self):
        rows = 4
        columns = 4
        board = make_board(rows, columns)

        expected = len(board)
        actual = rows * columns + 4  # Entries for 'Rows', 'Columns', 'Level 1 Border', 'Level 2 Border'
        self.assertEqual(expected, actual)

    def test_board_keys(self):
        rows = 3
        columns = 3
        board = make_board(rows, columns)

        expected = {(row, col) for row in range(rows) for col in range(columns)}
        expected.update(("Rows", "Columns", "Level 1 Border", "Level 2 Border"))
        actual = board.keys()
        self.assertEqual(expected, actual)

    def test_board_values(self):
        rows = 2
        columns = 2
        board = make_board(rows, columns)

        valid_room_descriptions_with_rows_columns = [
            "You're in a small underground parking garage.",
            "This room is full of well-cared for houseplants.",
            "You're in a lush forested room. The air smells delicious.",
            "A cool breeze wafts through an open window on your right.",
            "You find yourself in a convenience store.", "You're in an empty classroom.",
            "You're standing in a very quiet library. The room is tiny, but the ceiling is at least a few stories high."
            , "You're in a display bedroom at a furniture store. The bed looks really comfortable.",
            "A shag-carpeted conversation pit occupies the centre of this dimly lit living room.",
            "You're inside a humid greenhouse full of exotic tropical plants.", 2, 2, False, False]

        for value in board.values():
            self.assertIn(value, valid_room_descriptions_with_rows_columns)
