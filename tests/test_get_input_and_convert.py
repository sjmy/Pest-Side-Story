from unittest import TestCase
from io import StringIO
from unittest.mock import patch
from game import get_input_and_convert


class TestGetInputAndConvert(TestCase):
    @patch('builtins.input', return_value='4')
    def test_valid_integer_returns_int(self, _):
        expected = 4
        actual = get_input_and_convert("A relevant error message.")
        self.assertEqual(expected, actual)

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['two', '2'])
    def test_invalid_string_then_valid_integer(self, _, mock_output):
        expected_return = 2
        actual_return = get_input_and_convert("Please enter an integer.")
        expected_print = "Please enter an integer.\n"
        actual_print = mock_output.getvalue()
        self.assertIn(expected_print, actual_print)
        self.assertEqual(expected_return, actual_return)

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['', '-3'])
    def test_empty_string_then_negative_integer(self, _, mock_output):
        expected_return = -3
        actual_return = get_input_and_convert("Please enter an integer.")
        expected_print = "Please enter an integer.\n"
        actual_print = mock_output.getvalue()
        self.assertIn(expected_print, actual_print)
        self.assertEqual(expected_return, actual_return)
