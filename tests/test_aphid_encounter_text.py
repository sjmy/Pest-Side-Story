from unittest import TestCase
from io import StringIO
from unittest.mock import patch
from text import aphid_encounter_text


class TestAphidEncounterText(TestCase):
    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_aphid_encounter_text_option_one(self, mock_output, mock_choice):
        """Test aphid encounter text with first option."""
        mock_choice.return_value = (
            "The \u001b[31mAphids\u001b[0m sit there like idiots, "
            "completely unaware of their surroundings."
        )

        aphid_encounter_text()

        output = mock_output.getvalue()
        self.assertIn("Aphids", output)
        self.assertIn("sit there like idiots", output)
        self.assertIn("completely unaware", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_aphid_encounter_text_option_two(self, mock_output, mock_choice):
        """Test aphid encounter text with second option."""
        mock_choice.return_value = (
            "The annoying \u001b[31mAphids\u001b[0m mindlessly ruin "
            "the gardener's hard work."
        )

        aphid_encounter_text()

        output = mock_output.getvalue()
        self.assertIn("annoying", output)
        self.assertIn("Aphids", output)
        self.assertIn("mindlessly ruin", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_aphid_encounter_text_option_three(self, mock_output, mock_choice):
        """Test aphid encounter text with third option."""
        mock_choice.return_value = (
            "The \u001b[31mAphids\u001b[0m stare into the void without "
            "a thought in their useless brains."
        )

        aphid_encounter_text()

        output = mock_output.getvalue()
        self.assertIn("Aphids", output)
        self.assertIn("stare into the void", output)
        self.assertIn("useless brains", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_aphid_encounter_text_option_four(self, mock_output, mock_choice):
        """Test aphid encounter text with fourth option."""
        mock_choice.return_value = (
            "The dumb \u001b[31mAphids\u001b[0m just sit there, eating and excreting."
        )

        aphid_encounter_text()

        output = mock_output.getvalue()
        self.assertIn("dumb", output)
        self.assertIn("Aphids", output)
        self.assertIn("eating and excreting", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_aphid_encounter_text_option_five(self, mock_output, mock_choice):
        """Test aphid encounter text with fifth option."""
        mock_choice.return_value = (
            "The \u001b[31mAphids\u001b[0m slowly suck the life from "
            "the beautiful plant. Are they evil?"
        )

        aphid_encounter_text()

        output = mock_output.getvalue()
        self.assertIn("Aphids", output)
        self.assertIn("slowly suck the life", output)
        self.assertIn("Are they evil", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_aphid_encounter_text_option_six(self, mock_output, mock_choice):
        """Test aphid encounter text with sixth option."""
        mock_choice.return_value = (
            "The \u001b[31mAphids\u001b[0m slowly suck the life from "
            "the beautiful plant. Are they evil?"
        )

        aphid_encounter_text()

        output = mock_output.getvalue()
        self.assertIn("Aphids", output)
        self.assertIn("slowly suck the life", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_aphid_encounter_text_option_seven(self, mock_output, mock_choice):
        """Test aphid encounter text with seventh option."""
        mock_choice.return_value = (
            "The \u001b[31mAphids\u001b[0m just lay there, annoying you."
        )

        aphid_encounter_text()

        output = mock_output.getvalue()
        self.assertIn("Aphids", output)
        self.assertIn("just lay there", output)
        self.assertIn("annoying you", output)

    @patch("text.random.choice")
    def test_aphid_encounter_text_calls_random_choice(self, mock_choice):
        """Test that aphid_encounter_text calls random.choice once."""
        mock_choice.return_value = (
            "The \u001b[31mAphids\u001b[0m sit there like idiots, "
            "completely unaware of their surroundings."
        )

        aphid_encounter_text()

        mock_choice.assert_called_once()

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_aphid_encounter_text_prints_output(self, mock_output, mock_choice):
        """Test that aphid_encounter_text prints something to stdout."""
        mock_choice.return_value = (
            "The \u001b[31mAphids\u001b[0m sit there like idiots."
        )

        aphid_encounter_text()

        output = mock_output.getvalue()
        self.assertGreater(len(output), 0)
        self.assertTrue(output.endswith("\n"))
