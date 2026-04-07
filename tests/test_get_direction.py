from unittest import TestCase
from io import StringIO
from unittest.mock import patch
from game import get_direction


class TestGetDirection(TestCase):
    @patch('builtins.input', return_value='1')
    def test_valid_choice(self, _):
        expected = "North"
        actual = get_direction()
        self.assertEqual(expected, actual)

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['5', '2'])
    def test_invalid_integer_then_valid_choice(self, _, mock_output):
        get_direction()
        expected = ("\nWhere would you like to go?\n\n"
                    "\t1. North\n"
                    "\t2. South\n"
                    "\t3. East\n"
                    "\t4. West\n"
                    "\nThat is not a valid menu option. Please enter an integer from 1 to 4.\n\n")

        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('sys.stdout', new_callable=StringIO)
    @patch('builtins.input', side_effect=['four', '4'])
    def test_invalid_type_then_valid_choice(self, _, mock_output):
        get_direction()
        expected = ("\nWhere would you like to go?\n\n"
                    "\t1. North\n"
                    "\t2. South\n"
                    "\t3. East\n"
                    "\t4. West\n\n"
                    "Please enter an integer from 1 to 4.\n\n")

        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)
