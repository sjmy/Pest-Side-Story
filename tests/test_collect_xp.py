from unittest import TestCase
from unittest.mock import patch
from game import collect_xp


class TestCollectXp(TestCase):
    def test_collect_xp_increases_character_xp(self):
        character = {"Name": "Monty", "XP": 0}
        creature = {"Name": "Farmer Ant", "Attack": 2}

        collect_xp(character, creature)

        self.assertEqual(character["XP"], 2)

    def test_collect_xp_with_creature_attack_four(self):
        character = {"Name": "Monty", "XP": 0}
        creature = {"Name": "Soldier Ant", "Attack": 4}

        collect_xp(character, creature)

        self.assertEqual(character["XP"], 3)

    def test_collect_xp_with_creature_attack_one(self):
        character = {"Name": "Monty", "XP": 0}
        creature = {"Name": "Aphid", "Attack": 1}

        collect_xp(character, creature)

        self.assertEqual(character["XP"], 1)

    def test_collect_xp_adds_to_existing_xp(self):
        character = {"Name": "Monty", "XP": 10}
        creature = {"Name": "Farmer Ant", "Attack": 2}

        collect_xp(character, creature)

        self.assertEqual(character["XP"], 12)

    def test_collect_xp_with_odd_attack_value(self):
        character = {"Name": "Monty", "XP": 0}
        creature = {"Name": "Ant", "Attack": 5}

        collect_xp(character, creature)

        self.assertEqual(character["XP"], 3)

    def test_collect_xp_with_high_attack_value(self):
        character = {"Name": "Monty", "XP": 0}
        creature = {"Name": "Queen Ant", "Attack": 10}

        collect_xp(character, creature)

        self.assertEqual(character["XP"], 6)

    @patch("builtins.print")
    def test_collect_xp_prints_gain_message(self, mock_print):
        character = {"Name": "Monty", "XP": 0}
        creature = {"Name": "Farmer Ant", "Attack": 2}

        collect_xp(character, creature)

        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(
            any("gains" in str(call) and "XP" in str(call) for call in call_args)
        )

    @patch("builtins.print")
    def test_collect_xp_prints_character_name(self, mock_print):
        character = {"Name": "Monty", "XP": 0}
        creature = {"Name": "Farmer Ant", "Attack": 2}

        collect_xp(character, creature)

        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("Monty" in str(call) for call in call_args))

    @patch("builtins.print")
    def test_collect_xp_prints_correct_xp_amount(self, mock_print):
        character = {"Name": "Monty", "XP": 0}
        creature = {"Name": "Farmer Ant", "Attack": 4}

        collect_xp(character, creature)

        mock_print.assert_called()
        call_args = [str(call) for call in mock_print.call_args_list]
        self.assertTrue(any("3 XP" in str(call) for call in call_args))
