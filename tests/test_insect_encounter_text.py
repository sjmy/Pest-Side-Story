from unittest import TestCase
from io import StringIO
from unittest.mock import patch
from text import insect_encounter_text


class TestInsectEncounterText(TestCase):
    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_insect_encounter_text_option_one(self, mock_output, mock_choice):
        """Test insect encounter text with first option."""
        character = {"Name": "Monty"}

        mock_choice.return_value = (
            "\"Hi \u001b[34mMonty\u001b[0m! Answer my trivia question and I'll join you in your quest to "
            'defeat the \u001b[31mAnts\u001b[0m."'
        )

        insect_encounter_text(character)

        output = mock_output.getvalue()
        self.assertIn("Monty", output)
        self.assertIn("Answer my trivia question", output)
        self.assertIn("Ants", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_insect_encounter_text_option_two(self, mock_output, mock_choice):
        """Test insect encounter text with second option."""
        character = {"Name": "Monty"}

        mock_choice.return_value = (
            '"\u001b[34mMonty\u001b[0m! I have a question for you."'
        )

        insect_encounter_text(character)

        output = mock_output.getvalue()
        self.assertIn("Monty", output)
        self.assertIn("question for you", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_insect_encounter_text_option_three(self, mock_output, mock_choice):
        """Test insect encounter text with third option."""
        character = {"Name": "Monty"}

        mock_choice.return_value = (
            '"Ok \u001b[34mMonty\u001b[0m, get this right and I\'ll join you!"'
        )

        insect_encounter_text(character)

        output = mock_output.getvalue()
        self.assertIn("Monty", output)
        self.assertIn("get this right", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_insect_encounter_text_option_four(self, mock_output, mock_choice):
        """Test insect encounter text with fourth option."""
        character = {"Name": "Monty"}

        mock_choice.return_value = '"Get ready \u001b[34mMonty\u001b[0m, pop culture trivia question coming up!"'

        insect_encounter_text(character)

        output = mock_output.getvalue()
        self.assertIn("Monty", output)
        self.assertIn("pop culture trivia", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_insect_encounter_text_option_five(self, mock_output, mock_choice):
        """Test insect encounter text with fifth option."""
        character = {"Name": "Monty"}

        mock_choice.return_value = '"Hey \u001b[34mMonty\u001b[0m, quick question."'

        insect_encounter_text(character)

        output = mock_output.getvalue()
        self.assertIn("Monty", output)
        self.assertIn("quick question", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_insect_encounter_text_option_six(self, mock_output, mock_choice):
        """Test insect encounter text with sixth option."""
        character = {"Name": "Monty"}

        mock_choice.return_value = (
            "\"I'm not sure why, but I have a sudden urge to ask you a pop culture trivia question before "
            'I join you on your quest."'
        )

        insect_encounter_text(character)

        output = mock_output.getvalue()
        self.assertIn("sudden urge", output)
        self.assertIn("pop culture trivia", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_insect_encounter_text_option_seven(self, mock_output, mock_choice):
        """Test insect encounter text with seventh option."""
        character = {"Name": "Monty"}

        mock_choice.return_value = ('"I finally found you, \u001b[34mMonty\u001b[0m! I need to ask you something very '
                                    'important."')

        insect_encounter_text(character)

        output = mock_output.getvalue()
        self.assertIn("Monty", output)
        self.assertIn("I finally found you", output)
        self.assertIn("very important", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_insect_encounter_text_with_different_character_name(
            self, mock_output, mock_choice
    ):
        """Test insect encounter text uses the character name provided."""
        character = {"Name": "Alice"}

        mock_choice.return_value = '"Hey \u001b[34mAlice\u001b[0m, quick question."'

        insect_encounter_text(character)

        output = mock_output.getvalue()
        self.assertIn("Alice", output)

    def test_insect_encounter_text_missing_name_key(self):
        """Test that ValueError is raised when character is missing 'Name' key."""
        character = {}

        with self.assertRaises(ValueError):
            insect_encounter_text(character)

    @patch("text.random.choice")
    def test_insect_encounter_text_calls_random_choice(self, mock_choice):
        """Test insect_encounter_text calls random.choice."""
        character = {"Name": "Monty"}
        mock_choice.return_value = '"Test message"'

        insect_encounter_text(character)

        mock_choice.assert_called_once()
