from unittest import TestCase
from game import make_board


class TestMakeBoard(TestCase):
    def test_rows_value_error(self):
        with self.assertRaises(ValueError):
            rows = "two"
            columns = 2
            tile_descriptions = (f"Room {number}" for number in range(10))
            make_board(rows, columns, tile_descriptions)

    def test_columns_value_error(self):
        with self.assertRaises(ValueError):
            rows = 3
            columns = "three"
            tile_descriptions = (f"Room {number}" for number in range(10))
            make_board(rows, columns, tile_descriptions)

    def test_rows_zero_value_error(self):
        with self.assertRaises(ValueError):
            rows = 0
            columns = 5
            tile_descriptions = (f"Room {number}" for number in range(rows * columns))
            make_board(rows, columns, tile_descriptions)

    def test_columns_zero_value_error(self):
        with self.assertRaises(ValueError):
            rows = 5
            columns = 0
            tile_descriptions = (f"Room {number}" for number in range(rows * columns))
            make_board(rows, columns, tile_descriptions)

    def test_rows_negative_value_error(self):
        with self.assertRaises(ValueError):
            rows = -4
            columns = 5
            tile_descriptions = (f"Room {number}" for number in range(rows * columns))
            make_board(rows, columns, tile_descriptions)

    def test_columns_negative_value_error(self):
        with self.assertRaises(ValueError):
            rows = 5
            columns = -4
            tile_descriptions = (f"Room {number}" for number in range(rows * columns))
            make_board(rows, columns, tile_descriptions)

    def test_board_type(self):
        rows = 3
        columns = 4
        tile_descriptions = (f"Room {number}" for number in range(rows * columns))
        board = make_board(rows, columns, tile_descriptions)
        self.assertIsInstance(board, dict)

    def test_board_size(self):
        rows = 4
        columns = 4
        tile_descriptions = (f"Room {number}" for number in range(rows * columns))
        board = make_board(rows, columns, tile_descriptions)

        expected = len(board)
        actual = (rows * columns + 4)  # Entries for 'Rows', 'Columns', 'Level 1 Border', 'Level 2 Border'
        self.assertEqual(expected, actual)

    def test_board_keys(self):
        rows = 3
        columns = 3
        tile_descriptions = (f"Room {number}" for number in range(rows * columns))
        board = make_board(rows, columns, tile_descriptions)

        expected = {(row, col) for row in range(rows) for col in range(columns)}
        expected.update(("Rows", "Columns", "Level 1 Border", "Level 2 Border"))
        actual = board.keys()
        self.assertEqual(expected, actual)

    def test_board_values(self):
        rows = 2
        columns = 2
        tile_descriptions = (f"Room {number}" for number in range(rows * columns))
        board = make_board(rows, columns, tile_descriptions)

        valid_room_descriptions_with_rows_columns = [
            "Room 0", "Room 1", "Room 2", "Room 3", "Room 4", "Room 5", "Room 6", "Room 7", "Room 8", "Room 9", 2, 2,
            False, False]  # Extra values for 'Rows', 'Columns', 'Level 1 Border', 'Level 2 Border'

        for value in board.values():
            self.assertIn(value, valid_room_descriptions_with_rows_columns)
