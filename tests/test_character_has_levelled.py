from unittest import TestCase
from character import character_has_levelled


class TestCharacterHasLevelled(TestCase):
    def test_character_has_levelled_level_one_below_threshold(self):
        character = {"Name": "Monty", "Level": 1, "XP": 9}
        actual = character_has_levelled(character)
        self.assertFalse(actual)

    def test_character_has_levelled_level_one_at_threshold(self):
        character = {"Name": "Monty", "Level": 1, "XP": 10}
        actual = character_has_levelled(character)
        self.assertTrue(actual)

    def test_character_has_levelled_level_one_above_threshold(self):
        character = {"Name": "Monty", "Level": 1, "XP": 15}
        actual = character_has_levelled(character)
        self.assertTrue(actual)

    def test_character_has_levelled_level_one_high_xp(self):
        character = {"Name": "Monty", "Level": 1, "XP": 50}
        actual = character_has_levelled(character)
        self.assertTrue(actual)

    def test_character_has_levelled_level_two_below_threshold(self):
        character = {"Name": "Monty", "Level": 2, "XP": 24}
        actual = character_has_levelled(character)
        self.assertFalse(actual)

    def test_character_has_levelled_level_two_at_threshold(self):
        character = {"Name": "Monty", "Level": 2, "XP": 25}
        actual = character_has_levelled(character)
        self.assertTrue(actual)

    def test_character_has_levelled_level_two_above_threshold(self):
        character = {"Name": "Monty", "Level": 2, "XP": 30}
        actual = character_has_levelled(character)
        self.assertTrue(actual)

    def test_character_has_levelled_level_three_cannot_level(self):
        character = {"Name": "Monty", "Level": 3, "XP": 100}
        actual = character_has_levelled(character)
        self.assertFalse(actual)

    def test_character_has_levelled_level_one_zero_xp(self):
        character = {"Name": "Monty", "Level": 1, "XP": 0}
        actual = character_has_levelled(character)
        self.assertFalse(actual)

    def test_character_has_levelled_level_two_zero_xp(self):
        character = {"Name": "Monty", "Level": 2, "XP": 0}
        actual = character_has_levelled(character)
        self.assertFalse(actual)
