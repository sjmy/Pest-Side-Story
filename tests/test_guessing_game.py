from unittest import TestCase
from unittest.mock import patch
from io import StringIO
from game import guessing_game


class TestGuessingGame(TestCase):
    @patch('random.randint', return_value=3)
    @patch('builtins.input', return_value='3')
    def test_correct_guess_hp(self, _, __):
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
        guessing_game(character)

        expected = 5
        actual = character["Current HP"]
        self.assertEqual(expected, actual)

    @patch('random.randint', return_value=3)
    @patch('builtins.input', return_value='2')
    def test_wrong_guess_hp(self, _, __):
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
        guessing_game(character)

        expected = 4
        actual = character["Current HP"]
        self.assertEqual(expected, actual)

    @patch('sys.stdout', new_callable=StringIO)
    @patch('random.randint', return_value=3)
    @patch('builtins.input', side_effect=['two', '3'])
    def test_non_integer_input_then_correct_guess(self, _, __, mock_output):
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
        guessing_game(character)

        expected = ("A dark grey cat sits at your feet and looks at you.\n"
                    f"\nPlease enter an integer.\n"
                    "\n\"Correct!\" The cat loses interest and walks away.\n")
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('sys.stdout', new_callable=StringIO)
    @patch('random.randint', return_value=3)
    @patch('builtins.input', side_effect=['0', '3'])
    def test_guess_out_of_range_low_then_correct_guess(self, _, __, mock_output):
        lower = 1
        upper = 5
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
        guessing_game(character)

        expected = ("A dark grey cat sits at your feet and looks at you.\n"
                    f"\nPlease enter an integer between {lower} and {upper} inclusive.\n"
                    "\n\"Correct!\" The cat loses interest and walks away.\n")
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)

    @patch('sys.stdout', new_callable=StringIO)
    @patch('random.randint', return_value=3)
    @patch('builtins.input', side_effect=['6', '1'])
    def test_guess_out_of_range_high_then_incorrect_guess(self, _, __, mock_output):
        lower = 1
        upper = 5
        secret_number = 3
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
        guessing_game(character)

        expected = ("A dark grey cat sits at your feet and looks at you.\n"
                    f"\nPlease enter an integer between {lower} and {upper} inclusive.\n"
                    f"\n\"The number was {secret_number}; how embarrassing for you.\"\n"
                    f"The cat darts behind you and scampers up the wall to a small platform above the door.\n"
                    f"It sits and looks down on you.\n"
                    f"\n-1 HP\nYou now have {character["Current HP"]} HP.\n")
        actual = mock_output.getvalue()
        self.assertEqual(expected, actual)
