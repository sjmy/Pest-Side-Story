from unittest import TestCase
from unittest.mock import patch
from game import get_attack_value


class TestGetAttackValue(TestCase):
    def test_fists_attack_uses_attack_times_level(self):
        character = {
            "Name": "Monty",
            "Attack": 5,
            "Level": 1,
        }
        attack_value = get_attack_value(character, character)
        self.assertEqual(attack_value, 5)

    def test_fists_attack_with_level_three(self):
        character = {
            "Name": "Monty",
            "Attack": 2,
            "Level": 3,
        }
        attack_value = get_attack_value(character, character)
        self.assertEqual(attack_value, 6)

    @patch("builtins.print")
    def test_fists_attack_prints_use_fists(self, mock_print):
        character = {
            "Name": "Monty",
            "Attack": 1,
            "Level": 1,
        }
        get_attack_value(character, character)
        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("Use fists!" in str(call) for call in call_args))

    def test_item_attack_value_calculation(self):
        item = {"Name": "Garden Shears", "Attack": 4}
        character = {
            "Name": "Monty",
            "Attack": 1,
            "Level": 2,
        }
        attack_value = get_attack_value(item, character)
        expected_value = 4 * 2 // 2
        self.assertEqual(attack_value, expected_value)

    def test_item_attack_value_with_level_one(self):
        item = {"Name": "Rake", "Attack": 3}
        character = {
            "Name": "Monty",
            "Attack": 1,
            "Level": 1,
        }
        attack_value = get_attack_value(item, character)
        expected_value = 3 * 1 // 2
        self.assertEqual(attack_value, expected_value)

    def test_item_attack_value_with_high_attack(self):
        item = {"Name": "Sword", "Attack": 10}
        character = {
            "Name": "Monty",
            "Attack": 1,
            "Level": 3,
        }
        attack_value = get_attack_value(item, character)
        expected_value = 10 * 3 // 2
        self.assertEqual(attack_value, expected_value)

    @patch("builtins.print")
    def test_item_attack_prints_item_name(self, mock_print):
        item = {"Name": "Watering Can", "Attack": 2}
        character = {
            "Name": "Monty",
            "Attack": 1,
            "Level": 1,
        }
        get_attack_value(item, character)
        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("Watering Can" in str(call) for call in call_args))

    def test_diatomaceous_earth_with_uses_remaining(self):
        throw_generator = (x for x in [2, 1, 0])
        item = {"Name": "Diatomaceous Earth", "Attack": 4, "Throw": throw_generator}
        character = {
            "Name": "Monty",
            "Attack": 1,
            "Level": 2,
            "Items": [item],
        }
        attack_value = get_attack_value(item, character)
        expected_value = 4 * 2 // 2
        self.assertEqual(attack_value, expected_value)
        self.assertEqual(item["Remaining"], 2)

    def test_diatomaceous_earth_when_uses_exhausted(self):
        throw_generator = (x for x in [0])
        item = {"Name": "Diatomaceous Earth", "Attack": 5, "Throw": throw_generator}
        character = {
            "Name": "Monty",
            "Attack": 1,
            "Level": 2,
            "Items": [item],
        }
        attack_value = get_attack_value(item, character)
        expected_value = 5 * 2 // 2
        self.assertEqual(attack_value, expected_value)
        self.assertNotIn(item, character["Items"])

    @patch("builtins.print")
    def test_diatomaceous_earth_prints_attack_name(self, mock_print):
        throw_generator = (x for x in [1])
        item = {"Name": "Diatomaceous Earth", "Attack": 3, "Throw": throw_generator}
        character = {
            "Name": "Monty",
            "Attack": 1,
            "Level": 1,
            "Items": [],
        }
        get_attack_value(item, character)
        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("Diatomaceous Earth" in str(call) for call in call_args))
