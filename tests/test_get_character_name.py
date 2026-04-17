from unittest import TestCase
from io import StringIO
from unittest.mock import patch
from character import get_character_name


class TestGetCharacterName(TestCase):
    @patch("builtins.input", return_value="Alice")
    def test_get_character_name_valid_single_word(self, _):
        """Test that a valid single word name is returned."""
        expected = "Alice"
        actual = get_character_name()
        self.assertEqual(expected, actual)

    @patch("builtins.input", return_value="Bob")
    def test_get_character_name_valid_name_returns_string(self, _):
        """Test that get_character_name returns a string."""
        name = get_character_name()
        self.assertIsInstance(name, str)

    @patch("builtins.input", return_value="X")
    def test_get_character_name_single_character_name(self, _):
        """Test that a single character name is accepted."""
        expected = "X"
        actual = get_character_name()
        self.assertEqual(expected, actual)

    @patch("builtins.input", return_value="Sir Lancelot the Brave")
    def test_get_character_name_multi_word_name(self, _):
        """Test that a multi-word name is accepted."""
        expected = "Sir Lancelot the Brave"
        actual = get_character_name()
        self.assertEqual(expected, actual)

    @patch("sys.stdout", new_callable=StringIO)
    @patch("builtins.input", side_effect=["", "Charlie"])
    def test_get_character_name_empty_then_valid(self, _, mock_output):
        """Test that an empty name prompts the user to enter at least one character."""
        expected_name = "Charlie"
        actual_name = get_character_name()
        expected_message = "Please enter at least one character for your name."
        actual_output = mock_output.getvalue()

        self.assertEqual(expected_name, actual_name)
        self.assertIn(expected_message, actual_output)

    @patch("sys.stdout", new_callable=StringIO)
    @patch("builtins.input", side_effect=["", "", "Diana"])
    def test_get_character_name_multiple_empty_then_valid(
            self, _, mock_output
    ):
        """Test that multiple empty names prompt the user multiple times."""
        expected_name = "Diana"
        actual_name = get_character_name()
        expected_message = "Please enter at least one character for your name."
        actual_output = mock_output.getvalue()

        self.assertEqual(expected_name, actual_name)
        self.assertEqual(actual_output.count(expected_message), 2)

    @patch("builtins.input", return_value="   ")
    def test_get_character_name_whitespace_name(self, _):
        """Test that a name with only whitespace is accepted."""
        expected = "   "
        actual = get_character_name()
        self.assertEqual(expected, actual)

    @patch("sys.stdout", new_callable=StringIO)
    @patch("builtins.input", side_effect=["", "", "", "Frank"])
    def test_get_character_name_many_empty_then_valid(self, _, mock_output):
        """Test that many empty names prompt the user each time."""
        expected_name = "Frank"
        actual_name = get_character_name()
        expected_message = "Please enter at least one character for your name."
        actual_output = mock_output.getvalue()

        self.assertEqual(expected_name, actual_name)
        self.assertEqual(actual_output.count(expected_message), 3)
