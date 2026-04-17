from unittest import TestCase
from io import StringIO
from unittest.mock import patch
from text import ant_attack_dialogue


class TestAntAttackDialogue(TestCase):
    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_farmer_ant_first_option(self, mock_output, mock_choice):
        """Test Farmer Ant attack dialogue with first option."""
        ant = {"Name": "Farmer Ant"}

        mock_choice.return_value = "\"I'm just a farmer, I didn't sign up for this!\""

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("I'm just a farmer", output)
        self.assertIn("cowers and runs away", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_farmer_ant_second_option(self, mock_output, mock_choice):
        """Test Farmer Ant attack dialogue with second option."""
        ant = {"Name": "Farmer Ant"}

        mock_choice.return_value = '"I\'m telling! Mom!!"'

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("I'm telling! Mom!!", output)
        self.assertIn("cowers and runs away", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_farmer_ant_third_option(self, mock_output, mock_choice):
        """Test Farmer Ant attack dialogue with third option."""
        ant = {"Name": "Farmer Ant"}

        mock_choice.return_value = '"My precious honeydew! My sweet, sweet aphid poop!"'

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("My precious honeydew", output)
        self.assertIn("cowers and runs away", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_soldier_ant_first_option(self, mock_output, mock_choice):
        """Test Soldier Ant attack dialogue with first option."""
        ant = {"Name": "Soldier Ant"}

        mock_choice.return_value = f'"I\'m doing my part!" the \u001b[31mSoldier Ant\u001b[0m obediently shouts.'

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("I'm doing my part!", output)
        self.assertIn("obediently shouts", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_soldier_ant_second_option(self, mock_output, mock_choice):
        """Test Soldier Ant attack dialogue with second option."""
        ant = {"Name": "Soldier Ant"}

        mock_choice.return_value = f'"Back off! Get your own aphid poop!" the \u001b[31mSoldier Ant\u001b[0m barks.'

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("Back off!", output)
        self.assertIn("barks", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_soldier_ant_third_option(self, mock_output, mock_choice):
        """Test Soldier Ant attack dialogue with third option."""
        ant = {"Name": "Soldier Ant"}

        mock_choice.return_value = (f'"This is why I joined the army!" the \u001b[31mSoldier Ant\u001b[0m squeals in '
                                    f'delight.')

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("This is why I joined the army!", output)
        self.assertIn("squeals in delight", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_queens_guard_ant_first_option(
            self, mock_output, mock_choice
    ):
        """Test Queen's Guard Ant attack dialogue with first option."""
        ant = {"Name": "Queen's Guard Ant"}

        mock_choice.return_value = (f'"The Queen must be protected at all costs!" the \u001b[31mQueen\'s Guard '
                                    f'Ant\u001b[0m bellows.')

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("The Queen must be protected at all costs", output)
        self.assertIn("bellows", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_queens_guard_ant_second_option(
            self, mock_output, mock_choice
    ):
        """Test Queen's Guard Ant attack dialogue with second option."""
        ant = {"Name": "Queen's Guard Ant"}

        mock_choice.return_value = (
            f'"For the Queen!" the \u001b[31mQueen\'s Guard Ant\u001b[0m roars.'
        )

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("For the Queen!", output)
        self.assertIn("roars", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_queens_guard_ant_third_option(
            self, mock_output, mock_choice
    ):
        """Test Queen's Guard Ant attack dialogue with third option."""
        ant = {"Name": "Queen's Guard Ant"}

        mock_choice.return_value = (
            f'"Long live the Queen!" the \u001b[31mQueen\'s Guard Ant\u001b[0m howls.'
        )

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("Long live the Queen!", output)
        self.assertIn("howls", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_ant_queen_first_option(self, mock_output, mock_choice):
        """Test Ant Queen attack dialogue with first option."""
        ant = {"Name": "Ant Queen"}

        mock_choice.return_value = (
            f'"Don\'t stop me now!" the \u001b[31mAnt Queen\u001b[0m yells.'
        )

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("Don't stop me now!", output)
        self.assertIn("yells", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_ant_queen_second_option(self, mock_output, mock_choice):
        """Test Ant Queen attack dialogue with second option."""
        ant = {"Name": "Ant Queen"}

        mock_choice.return_value = (
            f'"Under pressure!" the \u001b[31mAnt Queen\u001b[0m chants.'
        )

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("Under pressure!", output)
        self.assertIn("chants", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_ant_queen_third_option(self, mock_output, mock_choice):
        """Test Ant Queen attack dialogue with third option."""
        ant = {"Name": "Ant Queen"}

        mock_choice.return_value = (
            f'"We are the champions!" the \u001b[31mAnt Queen\u001b[0m croons.'
        )

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("We are the champions!", output)
        self.assertIn("croons", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_ant_queen_fourth_option(self, mock_output, mock_choice):
        """Test Ant Queen attack dialogue with fourth option."""
        ant = {"Name": "Ant Queen"}

        mock_choice.return_value = (
            f'"Another one bites the dust!" the \u001b[31mAnt Queen\u001b[0m taunts.'
        )

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("Another one bites the dust!", output)
        self.assertIn("taunts", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_ant_queen_fifth_option(self, mock_output, mock_choice):
        """Test Ant Queen attack dialogue with fifth option."""
        ant = {"Name": "Ant Queen"}

        mock_choice.return_value = f'"I\'m a killer queen!" the \u001b[31mAnt Queen\u001b[0m shouts egotistically.'

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("I'm a killer queen!", output)
        self.assertIn("shouts egotistically", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_ant_queen_sixth_option(self, mock_output, mock_choice):
        """Test Ant Queen attack dialogue with sixth option."""
        ant = {"Name": "Ant Queen"}

        mock_choice.return_value = (
            f'"We will rock you!" the \u001b[31mAnt Queen\u001b[0m belts.'
        )

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("We will rock you!", output)
        self.assertIn("belts", output)

    @patch("text.random.choice")
    @patch("sys.stdout", new_callable=StringIO)
    def test_attack_dialogue_ant_queen_seventh_option(self, mock_output, mock_choice):
        """Test Ant Queen attack dialogue with seventh option."""
        ant = {"Name": "Ant Queen"}

        mock_choice.return_value = (
            f'"I want to break free!" the \u001b[31mAnt Queen\u001b[0m pleads.'
        )

        ant_attack_dialogue(ant)

        output = mock_output.getvalue()
        self.assertIn("I want to break free!", output)
        self.assertIn("pleads", output)
