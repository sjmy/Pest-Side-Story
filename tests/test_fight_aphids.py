from unittest import TestCase
from unittest.mock import patch
from game import fight_aphids


class TestFightAphids(TestCase):
    @patch("game.ansi_colours")
    @patch("game.collect_xp")
    @patch("game.character_attack")
    def test_fight_single_aphid_character_wins(
            self, mock_character_attack, mock_collect_xp, mock_ansi_colours
    ):
        """
        Test that a single aphid fight calls collect_xp when character attacks.
        """
        mock_ansi_colours.return_value = {
            "red": "",
            "yellow": "",
            "end": "",
            "blue": "",
        }
        character = {
            "Name": "Monty",
            "HP": 10,
            "Max HP": 11,
            "XP": 0,
            "Attack": 2,
            "Items": [],
            "Beneficial Insects": [],
        }
        aphids = [{"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0}]
        mock_character_attack.return_value = character

        fight_aphids(character, aphids)

        mock_collect_xp.assert_called_once()

    @patch("game.ansi_colours")
    @patch("game.collect_xp")
    @patch("game.character_attack")
    def test_fight_multiple_aphids_collect_xp_called_for_each(
            self, mock_character_attack, mock_collect_xp, mock_ansi_colours
    ):
        """
        Test that collect_xp is called for each aphid in the list.
        """
        mock_ansi_colours.return_value = {
            "yellow": "",
            "end": "",
            "blue": "",
            "red": "",
        }
        character = {
            "Name": "Monty",
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 2,
            "Items": [],
            "Beneficial Insects": [],
        }
        aphids = [
            {"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0},
            {"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0},
            {"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0},
        ]
        mock_character_attack.return_value = character

        fight_aphids(character, aphids)

        self.assertEqual(mock_collect_xp.call_count, 3)

    @patch("game.ansi_colours")
    @patch("game.character_attack")
    def test_fight_multiple_aphids_character_attack_called_for_each(
            self, mock_character_attack, mock_ansi_colours
    ):
        """
        Test that character_attack is called once for each aphid.
        """
        mock_ansi_colours.return_value = {
            "end": "",
            "blue": "",
            "yellow": "",
            "red": "",
        }
        character = {
            "Name": "Monty",
            "HP": 10,
            "Max HP": 10,
            "XP": 1,
            "Attack": 2,
            "Items": [],
            "Beneficial Insects": [],
        }
        aphids = [
            {"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0},
            {"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0},
        ]
        mock_character_attack.return_value = character

        fight_aphids(character, aphids)

        self.assertEqual(mock_character_attack.call_count, 2)

    @patch("builtins.print")
    @patch("game.ansi_colours")
    @patch("game.character_attack")
    def test_fight_aphid_with_tool_prints_correct_message(
            self,
            mock_character_attack,
            mock_ansi_colours,
            mock_print,
    ):
        """
        Test that fighting aphid with a tool prints the correct message format.
        """
        mock_ansi_colours.return_value = {
            "yellow": "",
            "end": "",
            "blue": "",
            "red": "",
        }
        character = {
            "Name": "Monty",
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 2,
            "Items": ["Diatomaceous Earth"],
            "Beneficial Insects": [],
        }
        aphids = [{"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0}]
        tool = {"Name": "Diatomaceous Earth", "Attack": 3}
        mock_character_attack.return_value = tool

        fight_aphids(character, aphids)

        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("Diatomaceous Earth" in str(call) for call in call_args))

    @patch("builtins.print")
    @patch("game.ansi_colours")
    @patch("game.character_attack")
    def test_fight_aphid_with_character_name_prints_correct_message(
            self,
            mock_character_attack,
            mock_ansi_colours,
            mock_print,
    ):
        """
        Test that fighting aphid with character name prints the correct message format.
        """
        mock_ansi_colours.return_value = {
            "yellow": "",
            "blue": "",
            "end": "",
            "red": "",
        }
        character = {
            "Name": "Monty",
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 3,
            "Items": [],
            "Beneficial Insects": [],
        }
        aphids = [{"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0}]
        mock_character_attack.return_value = character

        fight_aphids(character, aphids)

        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("Monty" in str(call) for call in call_args))

    @patch("game.ansi_colours")
    @patch("game.aphid_death_verb")
    @patch("game.aphid_encounter_text")
    @patch("game.character_attack")
    def test_fight_aphids_prints_encounter_text(
            self,
            mock_character_attack,
            mock_encounter_text,
            mock_death_verb,
            mock_ansi_colours,
    ):
        """
        Test that aphid_encounter_text is called during fight.
        """
        mock_ansi_colours.return_value = {
            "end": "",
            "blue": "",
            "yellow": "",
            "red": "",
        }
        character = {
            "Name": "Monty",
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 4,
            "Items": [],
            "Beneficial Insects": [],
        }
        aphids = [{"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0}]
        mock_character_attack.return_value = character
        mock_death_verb.return_value = "slays"

        fight_aphids(character, aphids)

        mock_encounter_text.assert_called_once()

    @patch("builtins.print")
    @patch("game.ansi_colours")
    @patch("game.aphid_death_verb")
    @patch("game.character_attack")
    def test_fight_aphids_prints_round_counter(
            self,
            mock_character_attack,
            mock_death_verb,
            mock_ansi_colours,
            mock_print,
    ):
        """
        Test that round counter is printed correctly for multiple aphids.
        """
        mock_ansi_colours.return_value = {
            "yellow": "",
            "end": "",
            "blue": "",
            "red": "",
        }
        character = {
            "Name": "Monty",
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 2,
            "Items": [],
            "Beneficial Insects": [],
        }
        aphids = [
            {"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0},
            {"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0},
        ]
        mock_character_attack.return_value = character
        mock_death_verb.return_value = "slays"

        fight_aphids(character, aphids)

        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("ROUND 1 of 2" in str(call) for call in call_args))
        self.assertTrue(any("ROUND 2 of 2" in str(call) for call in call_args))

    @patch("builtins.print")
    @patch("game.ansi_colours")
    @patch("game.character_attack")
    def test_fight_aphids_prints_final_kill_message(
            self,
            mock_character_attack,
            mock_ansi_colours,
            mock_print,
    ):
        """
        Test that final kill message is printed after defeating all aphids.
        """
        mock_ansi_colours.return_value = {
            "yellow": "",
            "end": "",
            "blue": "",
            "red": "",
        }
        character = {
            "Name": "Monty",
            "HP": 10,
            "Max HP": 10,
            "XP": 0,
            "Attack": 2,
            "Items": [],
            "Beneficial Insects": [],
        }
        aphids = [{"Name": "Aphid", "HP": 1, "Max HP": 1, "Attack": 0}]
        mock_character_attack.return_value = character

        fight_aphids(character, aphids)

        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(
            any("Aphids" in str(call) and "dead" in str(call) for call in call_args)
        )
