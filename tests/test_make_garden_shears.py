from unittest import TestCase
from creatures_and_items import make_garden_shears


class TestMakeGardenShears(TestCase):
    def test_make_garden_shears_type(self):
        garden_shears = make_garden_shears()
        self.assertIsInstance(garden_shears, dict)

    def test_make_garden_shears_keys(self):
        garden_shears = make_garden_shears()

        self.assertIn("Name", garden_shears)
        self.assertIn("Attack", garden_shears)

    def test_make_garden_shears_name(self):
        garden_shears = make_garden_shears()

        expected_name = "Garden Shears"
        actual_name = garden_shears["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_make_garden_shears_attack(self):
        garden_shears = make_garden_shears()

        expected_attack = 3
        actual_attack = garden_shears["Attack"]
        self.assertEqual(expected_attack, actual_attack)
