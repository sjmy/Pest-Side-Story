from unittest import TestCase
from unittest.mock import patch
from character import choose_target


class TestChooseTarget(TestCase):
    @patch("character.random.choice")
    def test_choose_target_returns_character_when_no_insects(self, mock_choice):
        """Test choose_target returns character when there are no beneficial insects."""
        character = {"Name": "Monty", "Beneficial Insects": []}
        mock_choice.return_value = character

        target = choose_target(character)

        self.assertEqual(target, character)

    @patch("character.random.choice")
    def test_choose_target_returns_character_from_options(self, mock_choice):
        """Test choose_target returns character when randomly selected."""
        character = {"Name": "Monty", "Beneficial Insects": []}
        mock_choice.return_value = character

        target = choose_target(character)

        self.assertIs(target, character)

    @patch("character.random.choice")
    def test_choose_target_with_one_insect(self, mock_choice):
        """Test choose_target can return a beneficial insect."""
        insect = {"Name": "Ladybug", "HP": 5}
        character = {"Name": "Monty", "Beneficial Insects": [insect]}
        mock_choice.return_value = insect

        target = choose_target(character)

        self.assertEqual(target, insect)

    @patch("character.random.choice")
    def test_choose_target_with_multiple_insects_returns_first(self, mock_choice):
        insect1 = {"Name": "Ladybug", "HP": 6}
        insect2 = {"Name": "Butterfly", "HP": 3}
        character = {"Name": "Monty", "Beneficial Insects": [insect1, insect2]}
        mock_choice.return_value = insect1

        target = choose_target(character)

        self.assertEqual(target, insect1)

    @patch("character.random.choice")
    def test_choose_target_with_multiple_insects_returns_second(self, mock_choice):
        """Test choose_target returns second insect when selected."""
        insect1 = {"Name": "Ladybug", "HP": 5}
        insect2 = {"Name": "Butterfly", "HP": 3}
        character = {"Name": "Monty", "Beneficial Insects": [insect1, insect2]}
        mock_choice.return_value = insect2

        target = choose_target(character)

        self.assertEqual(target, insect2)

    @patch("character.random.choice")
    def test_choose_target_with_three_insects(self, mock_choice):
        """Test choose_target with three beneficial insects."""
        insect1 = {"Name": "Ladybug", "HP": 5}
        insect2 = {"Name": "Butterfly", "HP": 3}
        insect3 = {"Name": "Bee", "HP": 4}
        character = {"Name": "Monty", "Beneficial Insects": [insect1, insect2, insect3]}
        mock_choice.return_value = insect2

        target = choose_target(character)

        self.assertEqual(target, insect2)

    @patch("character.random.choice")
    def test_choose_target_missing_beneficial_insects_key(self, mock_choice):
        """Test choose_target works when Beneficial Insects key is missing."""
        character = {"Name": "Monty"}
        mock_choice.return_value = character

        target = choose_target(character)

        self.assertEqual(target, character)

    @patch("character.random.choice")
    def test_choose_target_returns_dict(self, mock_choice):
        """Test choose_target returns a dictionary."""
        character = {"Name": "Monty", "Beneficial Insects": []}
        mock_choice.return_value = character

        target = choose_target(character)

        self.assertIsInstance(target, dict)
