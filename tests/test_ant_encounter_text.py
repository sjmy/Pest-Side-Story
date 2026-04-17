from unittest import TestCase
from io import StringIO
from unittest.mock import patch
from text import ant_encounter_text


class TestAntEncounterText(TestCase):
    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_encounter_farmer_ant_first_option(self, mock_output, mock_choice):
        """Test Farmer Ant encounter with first text option."""
        ant = {"Name": "Farmer Ant"}

        # Mock random.choice to return the first element from each list
        mock_choice.side_effect = [
            "The \u001b[31mFarmer Ant\u001b[0m notices your presence and scurries towards you for inspection.\n",
            '"Hey! You\'re not supposed to be here!" the \u001b[31mFarmer Ant\u001b[0m yelps. "This is a legitimate '
            'operation! Leave us alone!"',
        ]

        ant_encounter_text(ant)

        output = mock_output.getvalue()
        self.assertIn("Farmer Ant", output)
        self.assertIn("notices your presence", output)
        self.assertIn("Hey! You're not supposed to be here!", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_encounter_farmer_ant_second_option(self, mock_output, mock_choice):
        """Test Farmer Ant encounter with second text option."""
        ant = {"Name": "Farmer Ant"}

        mock_choice.side_effect = [
            "The \u001b[31mFarmer Ant\u001b[0m saunters over and looks at you curiously.\n",
            '"Just let us farm the honeydew in peace!" the \u001b[31mFarmer Ant\u001b[0m pleads. "I don\'t care if it '
            'comes out of aphid butts. It\'s delicious!"',
        ]

        ant_encounter_text(ant)

        output = mock_output.getvalue()
        self.assertIn("saunters over", output)
        self.assertIn("farm the honeydew", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_encounter_soldier_ant_first_option(self, mock_output, mock_choice):
        """Test Soldier Ant encounter with first text option."""
        ant = {"Name": "Soldier Ant"}

        mock_choice.side_effect = [
            "The \u001b[31mSoldier Ant\u001b[0m marches towards you at an unsettling pace.\n",
            '"Stop right there!" the \u001b[31mSoldier Ant\u001b[0m barks. "You\'re the one harassing our farmers, '
            'aren\'t you?"',
        ]

        ant_encounter_text(ant)

        output = mock_output.getvalue()
        self.assertIn("Soldier Ant", output)
        self.assertIn("marches towards you", output)
        self.assertIn("Stop right there!", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_encounter_soldier_ant_second_option(self, mock_output, mock_choice):
        """Test Soldier Ant encounter with second text option."""
        ant = {"Name": "Soldier Ant"}

        mock_choice.side_effect = [
            "The \u001b[31mSoldier Ant\u001b[0m advances toward you with purpose.\n",
            '"APHID KILLER!" shouts the \u001b[31mSoldier Ant\u001b[0m. "That\'s the aphid killer! Attack!!"',
        ]

        ant_encounter_text(ant)

        output = mock_output.getvalue()
        self.assertIn("advances toward you", output)
        self.assertIn("APHID KILLER", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_encounter_queens_guard_ant_first_option(self, mock_output, mock_choice):
        """Test Queen's Guard Ant encounter with first text option."""
        ant = {"Name": "Queen's Guard Ant"}

        mock_choice.side_effect = [
            "The \u001b[31mQueen's Guard Ant\u001b[0m has been waiting for you.\n",
            '"For the Queen!" the \u001b[31mQueen\'s Guard Ant\u001b[0m squeals as it charges towards you.',
        ]

        ant_encounter_text(ant)

        output = mock_output.getvalue()
        self.assertIn("Queen's Guard Ant", output)
        self.assertIn("has been waiting", output)
        self.assertIn("For the Queen!", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_encounter_queens_guard_ant_second_option(self, mock_output, mock_choice):
        """Test Queen's Guard Ant encounter with second text option."""
        ant = {"Name": "Queen's Guard Ant"}

        mock_choice.side_effect = [
            "The \u001b[31mQueen's Guard Ant\u001b[0m stops you in your tracks and looks at you with vacant eyes.\n",
            "The \u001b[31mQueen's Guard Ant\u001b[0m stares at you.",
        ]

        ant_encounter_text(ant)

        output = mock_output.getvalue()
        self.assertIn("stops you in your tracks", output)
        self.assertIn("stares at you", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_encounter_ant_queen_first_option(self, mock_output, mock_choice):
        """Test Ant Queen encounter with first text option."""
        ant = {"Name": "Ant Queen"}

        mock_choice.side_effect = [
            "The \u001b[31mAnt Queen\u001b[0m towers above you and flaps her giant wings. She is not happy.\n",
            '"How dare you slay our precious honeydew poopers!" the \u001b[31mAnt Queen\u001b[0m booms. "So much '
            'delicious nutrition, gone forever."',
        ]

        ant_encounter_text(ant)

        output = mock_output.getvalue()
        self.assertIn("Ant Queen", output)
        self.assertIn("towers above you", output)
        self.assertIn("How dare you slay", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_encounter_ant_queen_second_option(self, mock_output, mock_choice):
        """Test Ant Queen encounter with second text option."""
        ant = {"Name": "Ant Queen"}

        mock_choice.side_effect = [
            "The \u001b[31mAnt Queen\u001b[0m raises her head and spreads her wings. She is much bigger than the other "
            "ants.\n",
            '"Ugh! Dummies! Do I have to do everything myself?" the \u001b[31mAnt Queen\u001b[0m rolls her eyes and '
            'advances towards you.',
        ]

        ant_encounter_text(ant)

        output = mock_output.getvalue()
        self.assertIn("raises her head", output)
        self.assertIn("Do I have to do everything myself?", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_encounter_text_default_to_farmer_ant(self, mock_output, mock_choice):
        """Test that ant_encounter_text defaults to Farmer Ant when Name key is missing."""
        ant = {}

        mock_choice.side_effect = [
            "The \u001b[31mFarmer Ant\u001b[0m notices your presence and scurries towards you for inspection.\n",
            '"Hey! You\'re not supposed to be here!" the \u001b[31mFarmer Ant\u001b[0m yelps. "This is a legitimate '
            'operation! Leave us alone!"',
        ]

        ant_encounter_text(ant)

        output = mock_output.getvalue()
        self.assertIn("Farmer Ant", output)
