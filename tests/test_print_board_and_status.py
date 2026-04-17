from unittest import TestCase
from io import StringIO
from unittest.mock import patch
from board import print_board_and_status
from game import make_board, make_character
from board import get_tile_descriptions


class TestPrintBoardAndStatus(TestCase):
    def setUp(self):
        """Set up test fixtures for board and character."""
        self.character = make_character("Monty")
        tile_descriptions = get_tile_descriptions()
        self.board = make_board(10, 10, tile_descriptions)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_board_and_status_outputs_to_console(self, mock_output):
        """Test that the function produces output."""
        print_board_and_status(self.board, self.character)
        output = mock_output.getvalue()
        self.assertGreater(len(output), 0)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_board_and_status_contains_character_name(self, mock_output):
        """Test that the character's initial is displayed on the board."""
        print_board_and_status(self.board, self.character)
        output = mock_output.getvalue()
        self.assertIn("M", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_board_and_status_contains_border_characters(self, mock_output):
        """Test that the board border is displayed with corner and edge characters."""
        print_board_and_status(self.board, self.character)
        output = mock_output.getvalue()
        self.assertIn("+", output)
        self.assertIn("-", output)
        self.assertIn("|", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_board_and_status_character_at_different_position(self, mock_output):
        """Test that the character displays at a different position on the board."""
        self.character["X-coordinate"] = 2
        self.character["Y-coordinate"] = 3
        print_board_and_status(self.board, self.character)
        output = mock_output.getvalue()
        self.assertIn("M", output)

    def test_missing_character_x_coordinate(self):
        """Test that ValueError is raised when character is missing 'X-coordinate'."""
        invalid_character = {"Y-coordinate": 0, "Level": 1, "Name": "Test"}
        with self.assertRaises(ValueError):
            print_board_and_status(self.board, invalid_character)

    def test_missing_character_y_coordinate(self):
        """Test that ValueError is raised when character is missing 'Y-coordinate'."""
        invalid_character = {"X-coordinate": 0, "Level": 1, "Name": "Test"}
        with self.assertRaises(ValueError):
            print_board_and_status(self.board, invalid_character)

    def test_missing_character_level(self):
        """Test that ValueError is raised when character is missing 'Level'."""
        invalid_character = {"X-coordinate": 0, "Y-coordinate": 0, "Name": "Test"}
        with self.assertRaises(ValueError):
            print_board_and_status(self.board, invalid_character)

    def test_missing_board_rows(self):
        """Test that ValueError is raised when board is missing 'Rows'."""
        invalid_board = {
            "Columns": 5,
            "Level 1 Border": False,
            "Level 2 Border": False,
            (0, 0): "Room",
        }
        with self.assertRaises(ValueError):
            print_board_and_status(invalid_board, self.character)

    def test_missing_board_columns(self):
        """Test that ValueError is raised when board is missing 'Columns'."""
        invalid_board = {
            "Rows": 5,
            "Level 1 Border": False,
            "Level 2 Border": False,
            (0, 0): "Room",
        }
        with self.assertRaises(ValueError):
            print_board_and_status(invalid_board, self.character)

    def test_missing_board_level_1_border(self):
        """Test that ValueError is raised when board is missing 'Level 1 Border'."""
        invalid_board = {
            "Rows": 5,
            "Columns": 5,
            "Level 2 Border": False,
            (0, 0): "Room",
        }
        with self.assertRaises(ValueError):
            print_board_and_status(invalid_board, self.character)

    def test_missing_board_level_2_border(self):
        """Test that ValueError is raised when board is missing 'Level 2 Border'."""
        invalid_board = {
            "Rows": 5,
            "Columns": 5,
            "Level 1 Border": False,
            (0, 0): "Room",
        }
        with self.assertRaises(ValueError):
            print_board_and_status(invalid_board, self.character)

    def test_print_board_and_status_with_level_2_character(self):
        """Test that Level 1 Border is disabled when character is on Level 2."""
        self.character["Level"] = 2
        self.board["Level 1 Border"] = True
        print_board_and_status(self.board, self.character)
        self.assertFalse(self.board["Level 1 Border"])

    def test_print_board_and_status_with_level_3_character(self):
        """Test that both borders are disabled when character is on Level 3."""
        self.character["Level"] = 3
        self.board["Level 1 Border"] = True
        self.board["Level 2 Border"] = True
        print_board_and_status(self.board, self.character)
        self.assertFalse(self.board["Level 1 Border"])
        self.assertFalse(self.board["Level 2 Border"])

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_board_and_status_small_board(self, mock_output):
        """Test with a small board."""
        tile_descriptions = (f"Room {number}" for number in range(6))
        small_board = make_board(2, 3, tile_descriptions)
        character = make_character("Tiny")
        print_board_and_status(small_board, character)
        output = mock_output.getvalue()
        self.assertGreater(len(output), 0)
