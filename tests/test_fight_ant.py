from unittest import TestCase
from unittest.mock import patch
from game import fight_ant


class TestFightAnt(TestCase):
    @patch("game.ansi_colours")
    @patch("game.collect_xp")
    @patch("game.character_attack")
    def test_fight_farmer_ant_character_wins(
            self, mock_character_attack, mock_collect_xp, mock_ansi_colours
    ):
        mock_ansi_colours.return_value = {
            "bright_magenta": "",
            "end": "",
            "yellow": "",
            "red": "",
            "blue": "",
            "bright_green": "",
            "bright_white": "",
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
        ant = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5, "Attack": 1}
        mock_character_attack.return_value = character

        fight_ant(character, ant)

        mock_collect_xp.assert_called()

    @patch("game.ansi_colours")
    @patch("game.is_alive")
    @patch("game.character_attack")
    def test_fight_farmer_ant_exits_after_character_attacks(
            self,
            mock_character_attack,
            mock_is_alive,
            mock_ansi_colours,
    ):
        """
        Test that Farmer Ant battle exits after character attacks (no ant retaliation).
        """
        mock_ansi_colours.return_value = {
            "bright_green": "",
            "bright_white": "",
            "bright_magenta": "",
            "end": "",
            "yellow": "",
            "red": "",
            "blue": "",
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
        ant = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5, "Attack": 1}
        mock_is_alive.side_effect = [True, True, True, True]
        mock_character_attack.return_value = character

        fight_ant(character, ant)

        self.assertEqual(mock_character_attack.call_count, 1)

    @patch("game.ansi_colours")
    @patch("game.ant_attack_dialogue")
    @patch("game.is_alive")
    @patch("game.character_attack")
    def test_fight_ant_queen_multiple_rounds(
            self,
            mock_character_attack,
            mock_is_alive,
            mock_ant_dialogue,
            mock_ansi_colours,
    ):
        mock_ansi_colours.return_value = {
            "bright_magenta": "",
            "end": "",
            "yellow": "",
            "red": "",
            "blue": "",
            "bright_green": "",
            "bright_white": "",
        }
        character = {
            "Name": "Monty",
            "HP": 20,
            "Max HP": 21,
            "XP": 0,
            "Attack": 3,
            "Items": [],
            "Beneficial Insects": [],
        }
        ant = {"Name": "Ant Queen", "HP": 15, "Max HP": 15, "Attack": 2}
        mock_is_alive.side_effect = [True, True, True, True, True, False, False]
        mock_character_attack.return_value = character

        fight_ant(character, ant)

        self.assertEqual(mock_character_attack.call_count, 2)
        self.assertEqual(mock_ant_dialogue.call_count, 1)

    @patch("game.ansi_colours")
    @patch("game.attack_target")
    @patch("game.is_alive")
    @patch("game.character_attack")
    def test_fight_ant_queen_character_takes_damage(
            self,
            mock_character_attack,
            mock_is_alive,
            mock_attack_target,
            mock_ansi_colours,
    ):
        mock_ansi_colours.return_value = {
            "bright_magenta": "",
            "end": "",
            "yellow": "",
            "red": "",
            "blue": "",
            "bright_green": "",
            "bright_white": "",
        }
        character = {
            "Name": "Monty",
            "HP": 20,
            "Max HP": 20,
            "XP": 0,
            "Attack": 3,
            "Items": [],
            "Beneficial Insects": [],
        }
        ant = {"Name": "Ant Queen", "HP": 15, "Max HP": 15, "Attack": 2}
        mock_is_alive.side_effect = [True, True, True, True, True, False, False]
        mock_character_attack.return_value = character

        fight_ant(character, ant)

        mock_attack_target.assert_called_once_with(character, ant["Attack"], character)

    @patch("game.ansi_colours")
    @patch("game.collect_xp")
    @patch("game.is_alive")
    @patch("game.character_attack")
    def test_fight_ant_character_dies(
            self,
            mock_character_attack,
            mock_is_alive,
            mock_collect_xp,
            mock_ansi_colours,
    ):
        mock_ansi_colours.return_value = {
            "bright_magenta": "",
            "end": "",
            "yellow": "",
            "red": "",
            "blue": "",
            "bright_green": "",
            "bright_white": "",
        }
        character = {
            "Name": "Monty",
            "HP": 0,
            "Max HP": 10,
            "XP": 0,
            "Attack": 2,
            "Items": [],
            "Beneficial Insects": [],
        }
        ant = {"Name": "Soldier Ant", "HP": 10, "Max HP": 10, "Attack": 2}
        mock_is_alive.side_effect = [False, True]
        mock_character_attack.return_value = character

        fight_ant(character, ant)

        mock_character_attack.assert_not_called()
        mock_collect_xp.assert_not_called()

    @patch("game.ansi_colours")
    @patch("game.is_alive")
    @patch("game.character_attack")
    def test_fight_ant_stops_after_ant_dies_in_round(
            self,
            mock_character_attack,
            mock_is_alive,
            mock_ansi_colours,
    ):
        mock_ansi_colours.return_value = {
            "bright_magenta": "",
            "end": "",
            "yellow": "",
            "blue": "",
            "bright_green": "",
            "bright_white": "",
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
        ant = {"Name": "Soldier Ant", "HP": 5, "Max HP": 5, "Attack": 1}
        mock_is_alive.side_effect = [True, True, False, False]
        mock_character_attack.return_value = character

        fight_ant(character, ant)

        self.assertEqual(mock_character_attack.call_count, 1)

    @patch("builtins.print")
    @patch("game.ansi_colours")
    @patch("game.is_alive")
    @patch("game.character_attack")
    def test_fight_ant_queen_prints_fight_header(
            self,
            mock_character_attack,
            mock_is_alive,
            mock_ansi_colours,
            mock_print,
    ):
        mock_ansi_colours.return_value = {
            "end": "",
            "yellow": "",
            "red": "",
            "blue": "",
            "bright_green": "",
            "bright_white": "",
            "bright_magenta": "",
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
        ant = {"Name": "Ant Queen", "HP": 15, "Max HP": 15, "Attack": 2}
        mock_is_alive.side_effect = [True, True, False, False]
        mock_character_attack.return_value = character

        fight_ant(character, ant)

        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("ANT QUEEN" in str(call) for call in call_args))

    @patch("builtins.print")
    @patch("game.ansi_colours")
    @patch("game.is_alive")
    @patch("game.character_attack")
    def test_fight_farmer_ant_prints_fight_header(
            self,
            mock_character_attack,
            mock_is_alive,
            mock_ansi_colours,
            mock_print,
    ):
        mock_ansi_colours.return_value = {
            "bright_magenta": "",
            "end": "",
            "red": "",
            "blue": "",
            "bright_green": "",
            "bright_white": "",
            "yellow": "",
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
        ant = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5, "Attack": 1}
        mock_is_alive.side_effect = [True, True, False, False]
        mock_character_attack.return_value = character

        fight_ant(character, ant)

        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("ANT" in str(call) for call in call_args))

    @patch("builtins.print")
    @patch("game.ansi_colours")
    @patch("game.is_alive")
    @patch("game.character_attack")
    def test_fight_ant_queen_death_message(
            self,
            mock_character_attack,
            mock_is_alive,
            mock_ansi_colours,
            mock_print,
    ):
        mock_ansi_colours.return_value = {
            "bright_magenta": "",
            "yellow": "",
            "red": "",
            "blue": "",
            "bright_green": "",
            "bright_white": "",
            "end": "",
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
        ant = {"Name": "Ant Queen", "HP": 5, "Max HP": 5, "Attack": 1}
        mock_is_alive.side_effect = [True, True, False, False]
        mock_character_attack.return_value = character

        fight_ant(character, ant)

        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("dead" in str(call).lower() for call in call_args))

    @patch("game.ansi_colours")
    @patch("game.is_alive")
    @patch("game.character_attack")
    def test_fight_ant_with_default_ant_name(
            self,
            mock_character_attack,
            mock_is_alive,
            mock_ansi_colours,
    ):
        mock_ansi_colours.return_value = {
            "bright_magenta": "",
            "yellow": "",
            "red": "",
            "end": "",
            "blue": "",
            "bright_green": "",
            "bright_white": "",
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
        ant = {"HP": 5, "Max HP": 5, "Attack": 1}
        mock_is_alive.side_effect = [True, True, False, False]
        mock_character_attack.return_value = character

        fight_ant(character, ant)

        mock_character_attack.assert_called_once()

    @patch("game.ansi_colours")
    @patch("game.is_alive")
    @patch("game.ant_encounter_text")
    @patch("game.character_attack")
    def test_fight_ant_calls_ant_encounter_text(
            self,
            mock_character_attack,
            mock_encounter,
            mock_is_alive,
            mock_ansi_colours,
    ):
        mock_ansi_colours.return_value = {
            "bright_magenta": "",
            "end": "",
            "yellow": "",
            "red": "",
            "bright_green": "",
            "bright_white": "",
            "blue": "",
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
        ant = {"Name": "Soldier Ant", "HP": 5, "Max HP": 5, "Attack": 1}
        mock_is_alive.side_effect = [True, False, False]
        mock_character_attack.return_value = character

        fight_ant(character, ant)

        mock_encounter.assert_called_once_with(ant)
