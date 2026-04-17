from unittest import TestCase
from unittest.mock import patch
from character import level_up_character


class TestLevelUpCharacter(TestCase):
    @patch("character.ansi_colours")
    def test_level_up_character_increases_level(self, mock_colours):
        mock_colours.return_value = {
            "bright_white": "",
            "bright_cyan": "",
            "bright_green": "",
            "end": "",
        }
        character = {"Name": "Monty", "Level": 1, "HP": 10, "Max HP": 10}

        level_up_character(character)

        self.assertEqual(character["Level"], 2)

    @patch("character.ansi_colours")
    def test_level_up_character_increases_max_hp(self, mock_colours):
        mock_colours.return_value = {
            "bright_white": "",
            "end": "",
            "bright_cyan": "",
            "bright_green": "",
        }
        character = {"Name": "Monty", "Level": 1, "HP": 10, "Max HP": 10}

        level_up_character(character)

        self.assertEqual(character["Max HP"], 15)

    @patch("character.ansi_colours")
    def test_level_up_character_sets_hp_to_max_hp(self, mock_colours):
        mock_colours.return_value = {
            "bright_white": "",
            "end": "",
            "bright_cyan": "",
            "bright_green": "",
        }
        character = {"Name": "Monty", "Level": 1, "HP": 5, "Max HP": 10}

        level_up_character(character)

        self.assertEqual(character["HP"], 15)

    @patch("character.ansi_colours")
    def test_level_up_character_from_level_two(self, mock_colours):
        mock_colours.return_value = {
            "bright_white": "",
            "end": "",
            "bright_cyan": "",
            "bright_green": "",
        }
        character = {"Name": "Monty", "Level": 2, "HP": 15, "Max HP": 15}

        level_up_character(character)

        self.assertEqual(character["Level"], 3)
        self.assertEqual(character["Max HP"], 20)
        self.assertEqual(character["HP"], 20)

    @patch("character.ansi_colours")
    def test_level_up_character_from_level_three(self, mock_colours):
        mock_colours.return_value = {
            "bright_white": "",
            "end": "",
            "bright_cyan": "",
            "bright_green": "",
        }
        character = {"Name": "Monty", "Level": 3, "HP": 20, "Max HP": 20}

        level_up_character(character)

        self.assertEqual(character["Level"], 4)
        self.assertEqual(character["Max HP"], 25)
        self.assertEqual(character["HP"], 25)

    @patch("character.ansi_colours")
    def test_level_up_character_with_damaged_hp(self, mock_colours):
        mock_colours.return_value = {
            "bright_white": "",
            "end": "",
            "bright_cyan": "",
            "bright_green": "",
        }
        character = {"Name": "Monty", "Level": 1, "HP": 3, "Max HP": 10}

        level_up_character(character)

        self.assertEqual(character["HP"], 15)
        self.assertEqual(character["Max HP"], 15)

    @patch("character.ansi_colours")
    def test_level_up_character_all_changes_together(self, mock_colours):
        mock_colours.return_value = {
            "bright_white": "",
            "end": "",
            "bright_cyan": "",
            "bright_green": "",
        }
        character = {"Name": "Monty", "Level": 1, "HP": 1, "Max HP": 10}

        level_up_character(character)

        self.assertEqual(character["Level"], 2)
        self.assertEqual(character["Max HP"], 15)
        self.assertEqual(character["HP"], 15)

    @patch("character.ansi_colours")
    def test_level_up_character_full_hp(self, mock_colours):
        mock_colours.return_value = {
            "bright_white": "",
            "end": "",
            "bright_cyan": "",
            "bright_green": "",
        }
        character = {"Name": "Monty", "Level": 1, "HP": 10, "Max HP": 10}

        level_up_character(character)

        self.assertEqual(character["Level"], 2)
        self.assertEqual(character["Max HP"], 15)
        self.assertEqual(character["HP"], 15)
