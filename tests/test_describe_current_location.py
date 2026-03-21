from unittest import TestCase
from io import StringIO
from unittest.mock import patch
from game import describe_current_location


class TestDescribeCurrentLocation(TestCase):
    @patch('sys.stdout', new_callable=StringIO)
    def test_description_board_coordinate_exists(self, mock_output):
        board = {(0, 0): "A cozy little room.", (0, 1): "An empty room."}
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
        describe_current_location(board, character)

        expected = f"{board[(0, 0)]}\n"
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('sys.stdout', new_callable=StringIO)
    def test_description_board_coordinate_does_not_exist(self, mock_output):
        board = {(0, 0): "A cozy little room.", (0, 1): "An empty room."}
        character = {"X-coordinate": 1, "Y-coordinate": 1, "Current HP": 5}
        describe_current_location(board, character)

        expected = "That coordinate does not exist on the board.\n"
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('sys.stdout', new_callable=StringIO)
    def test_description_character_coordinate_does_not_exist(self, mock_output):
        board = {(0, 0): "A cozy little room."}
        character = {"Y-coordinate": 0}
        describe_current_location(board, character)

        expected = "That coordinate does not exist on the board.\n"
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)
