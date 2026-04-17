from unittest import TestCase
from io import StringIO
from unittest.mock import patch
from game import get_user_choice


class TestGetUserChoice(TestCase):
    @patch('builtins.input', return_value='1')
    def test_valid_choice(self, _):
        menu = {1: "North", 2: "South", 3: "East", 4: "West"}
        expected = "North"
        actual = get_user_choice(menu)
        self.assertEqual(expected, actual)

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['5', '2'])
    def test_invalid_integer_then_valid_choice(self, _, mock_output):
        menu = {1: "North", 2: "South", 3: "East", 4: "West"}
        get_user_choice(menu)
        expected = f"\nThat is not a valid menu option. Please enter an integer from 1 to {len(menu)}.\n\n"

        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['four', '4'])
    def test_invalid_type_then_valid_choice(self, _, mock_output):
        menu = {1: "North", 2: "South", 3: "East", 4: "West"}
        get_user_choice(menu)
        expected = f"\nPlease enter an integer from 1 to {len(menu)}.\n\n"

        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['0', '1'])
    def test_zero_then_valid_choice(self, _, mock_output):
        menu = {1: "North", 2: "South", 3: "East", 4: "West"}
        get_user_choice(menu)
        expected = f"\nThat is not a valid menu option. Please enter an integer from 1 to {len(menu)}.\n\n"
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)
