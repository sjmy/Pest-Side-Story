from unittest import TestCase
from collections.abc import Generator
from creatures_and_items import make_diatomaceous_earth


class TestMakeDiatomaceousEarth(TestCase):
    def test_make_diatomaceous_earth_type(self):
        diatomaceous_earth = make_diatomaceous_earth()
        self.assertIsInstance(diatomaceous_earth, dict)

    def test_make_diatomaceous_earth_keys(self):
        diatomaceous_earth = make_diatomaceous_earth()

        self.assertIn("Name", diatomaceous_earth)
        self.assertIn("Attack", diatomaceous_earth)
        self.assertIn("Remaining", diatomaceous_earth)
        self.assertIn("Throw", diatomaceous_earth)

    def test_make_diatomaceous_earth_name(self):
        diatomaceous_earth = make_diatomaceous_earth()

        expected_name = "Diatomaceous Earth"
        actual_name = diatomaceous_earth["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_make_diatomaceous_earth_attack(self):
        diatomaceous_earth = make_diatomaceous_earth()

        expected_attack = 4
        actual_attack = diatomaceous_earth["Attack"]
        self.assertEqual(expected_attack, actual_attack)

    def test_make_diatomaceous_earth_remaining(self):
        diatomaceous_earth = make_diatomaceous_earth()

        expected_remaining = 3
        actual_remaining = diatomaceous_earth["Remaining"]
        self.assertEqual(expected_remaining, actual_remaining)

    def test_make_diatomaceous_earth_throw_is_generator(self):
        diatomaceous_earth = make_diatomaceous_earth()

        self.assertIsInstance(diatomaceous_earth["Throw"], Generator)
