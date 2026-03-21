from unittest import TestCase
from game import is_alive


class TestIsAlive(TestCase):
    def test_is_alive_with_hp_five(self):
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 5}
        actual = is_alive(character)
        self.assertTrue(actual)

    def test_is_alive_with_hp_one(self):
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 1}
        actual = is_alive(character)
        self.assertTrue(actual)

    def test_is_alive_with_hp_zero(self):
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": 0}
        actual = is_alive(character)
        self.assertFalse(actual)

    def test_is_alive_with_negative_hp_one(self):
        character = {"X-coordinate": 0, "Y-coordinate": 0, "Current HP": -1}
        actual = is_alive(character)
        self.assertFalse(actual)
