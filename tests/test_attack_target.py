from unittest import TestCase
from unittest.mock import patch
from game import attack_target


class TestAttackTarget(TestCase):
    def test_attack_target_ant_reduces_hp(self):
        ant = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": []}
        attack_value = 2

        attack_target(ant, attack_value, character)

        self.assertEqual(ant["HP"], 3)

    def test_attack_target_ant_hp_stays_positive(self):
        ant = {"Name": "Soldier Ant", "HP": 10, "Max HP": 10}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": []}
        attack_value = 3

        attack_target(ant, attack_value, character)

        self.assertGreater(ant["HP"], 0)

    @patch("builtins.print")
    def test_attack_target_ant_survives_prints_hp_loss(self, mock_print):
        ant = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": []}
        attack_value = 2

        attack_target(ant, attack_value, character)

        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(
            any("loses" in str(call) and "HP" in str(call) for call in call_args)
        )

    def test_attack_target_aphid_reduces_hp(self):
        aphid = {"Name": "Aphid", "HP": 3, "Max HP": 3}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": []}
        attack_value = 1

        attack_target(aphid, attack_value, character)

        self.assertEqual(aphid["HP"], 2)

    @patch("game.remove_beneficial_insect")
    def test_attack_target_beneficial_insect_dies_removes_insect(self, mock_remove_insect):
        insect = {"Name": "Ladybug", "HP": 2, "Max HP": 5}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": [insect]}
        attack_value = 5

        attack_target(insect, attack_value, character)

        self.assertEqual(insect["HP"], -3)
        mock_remove_insect.assert_called_once_with(character, insect)

    @patch("builtins.print")
    def test_attack_target_beneficial_insect_dies_prints_is_dead(self, mock_print):
        insect = {"Name": "Ladybug", "HP": 2, "Max HP": 5}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": [insect]}
        attack_value = 5

        attack_target(insect, attack_value, character)

        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("is dead" in str(call) for call in call_args))

    @patch("builtins.print")
    def test_attack_target_beneficial_insect_survives_prints_hp_loss(self, mock_print):
        insect = {"Name": "Ladybug", "HP": 5, "Max HP": 10}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": [insect]}
        attack_value = 3

        attack_target(insect, attack_value, character)

        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(
            any("loses" in str(call) and "HP" in str(call) for call in call_args)
        )

    @patch("game.remove_item")
    def test_attack_target_garden_shears_destroyed(self, mock_remove_item):
        item = {"Name": "Garden Shears", "Attack": 5}
        character = {"Name": "Monty", "Items": [item], "Beneficial Insects": []}
        attack_value = 10

        attack_target(item, attack_value, character)

        mock_remove_item.assert_called_once_with(character, item)

    @patch("builtins.print")
    def test_attack_target_garden_shears_prints_is_destroyed(self, mock_print):
        item = {"Name": "Garden Shears", "Attack": 5}
        character = {"Name": "Monty", "Items": [item], "Beneficial Insects": []}
        attack_value = 10

        attack_target(item, attack_value, character)

        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("is destroyed" in str(call) for call in call_args))

    @patch("game.remove_item")
    def test_attack_target_diatomaceous_earth_destroyed(self, mock_remove_item):
        item = {"Name": "Diatomaceous Earth", "Throw": (i for i in [0])}
        character = {"Name": "Monty", "Items": [item], "Beneficial Insects": []}
        attack_value = 5

        attack_target(item, attack_value, character)

        mock_remove_item.assert_called_once_with(character, item)

    @patch("builtins.print")
    def test_attack_target_diatomaceous_earth_prints_is_destroyed(self, mock_print):
        item = {"Name": "Diatomaceous Earth", "Throw": (number for number in [0])}
        character = {"Name": "Monty", "Items": [item], "Beneficial Insects": []}
        attack_value = 5

        attack_target(item, attack_value, character)

        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("is destroyed" in str(call) for call in call_args))

    def test_attack_target_large_damage_reduces_hp_significantly(self):
        ant = {"Name": "Queen's Guard Ant", "HP": 20, "Max HP": 20}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": []}
        attack_value = 15

        attack_target(ant, attack_value, character)

        self.assertEqual(ant["HP"], 5)

    def test_attack_target_queen_ant_attacked(self):
        ant = {"Name": "Ant Queen", "HP": 15, "Max HP": 15}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": []}
        attack_value = 5

        attack_target(ant, attack_value, character)

        self.assertEqual(ant["HP"], 10)

    def test_attack_target_soldier_ant_reduces_hp(self):
        ant = {"Name": "Soldier Ant", "HP": 8, "Max HP": 8}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": []}
        attack_value = 3

        attack_target(ant, attack_value, character)

        self.assertEqual(ant["HP"], 5)

    def test_attack_target_zero_damage(self):
        ant = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": []}
        attack_value = 0

        attack_target(ant, attack_value, character)

        self.assertEqual(ant["HP"], 5)

    def test_attack_target_one_damage(self):
        ant = {"Name": "Farmer Ant", "HP": 5, "Max HP": 5}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": []}
        attack_value = 1

        attack_target(ant, attack_value, character)

        self.assertEqual(ant["HP"], 4)

    @patch("game.remove_beneficial_insect")
    def test_attack_target_insect_hp_exactly_zero(self, mock_remove_insect):
        insect = {"Name": "Bumblebee", "HP": 5, "Max HP": 5}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": [insect]}
        attack_value = 5

        attack_target(insect, attack_value, character)

        self.assertEqual(insect["HP"], 0)
        mock_remove_insect.assert_called_once()
