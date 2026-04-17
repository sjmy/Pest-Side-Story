from unittest import TestCase
from unittest.mock import patch
from creatures_and_items import make_insect


class TestMakeInsect(TestCase):
    def test_make_insect_type(self):
        character = {"Level": 1}
        insect = make_insect(character)
        self.assertIsInstance(insect, dict)

    def test_make_insect_keys(self):
        character = {"Level": 1}
        insect = make_insect(character)

        self.assertIn("Name", insect)
        self.assertIn("HP", insect)
        self.assertIn("Max HP", insect)
        self.assertIn("Attack", insect)

    def test_make_insect_level_1_name(self):
        character = {"Level": 1}
        insect = make_insect(character)

        expected_name = "Ladybug"
        actual_name = insect["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_make_insect_level_1_hp(self):
        character = {"Level": 1}
        insect = make_insect(character)

        expected_hp = 10
        actual_hp = insect["HP"]
        self.assertEqual(expected_hp, actual_hp)

    def test_make_insect_level_1_max_hp(self):
        character = {"Level": 1}
        insect = make_insect(character)

        expected_max_hp = 10
        actual_max_hp = insect["Max HP"]
        self.assertEqual(expected_max_hp, actual_max_hp)

    def test_make_insect_level_1_attack(self):
        character = {"Level": 1}
        insect = make_insect(character)

        expected_attack = 2
        actual_attack = insect["Attack"]
        self.assertEqual(expected_attack, actual_attack)

    @patch("creatures_and_items.random.randint", return_value=1)
    def test_make_insect_level_2_name_hoverfly(self, _):
        character = {"Level": 2}
        insect = make_insect(character)

        expected_name = "Hoverfly"
        actual_name = insect["Name"]
        self.assertEqual(expected_name, actual_name)

    @patch("creatures_and_items.random.randint", return_value=2)
    def test_make_insect_level_2_name_lacewing(self, _):
        character = {"Level": 2}
        insect = make_insect(character)

        expected_name = "Lacewing"
        actual_name = insect["Name"]
        self.assertEqual(expected_name, actual_name)

    @patch("creatures_and_items.random.randint", return_value=1)
    def test_make_insect_level_2_hp(self, _):
        character = {"Level": 2}
        insect = make_insect(character)

        expected_hp = 12
        actual_hp = insect["HP"]
        self.assertEqual(expected_hp, actual_hp)

    @patch("creatures_and_items.random.randint", return_value=1)
    def test_make_insect_level_2_max_hp(self, _):
        character = {"Level": 2}
        insect = make_insect(character)

        expected_max_hp = 12
        actual_max_hp = insect["Max HP"]
        self.assertEqual(expected_max_hp, actual_max_hp)

    @patch("creatures_and_items.random.randint", return_value=1)
    def test_make_insect_level_2_attack(self, _):
        character = {"Level": 2}
        insect = make_insect(character)

        expected_attack = 4
        actual_attack = insect["Attack"]
        self.assertEqual(expected_attack, actual_attack)

    def test_make_insect_level_3_name(self):
        character = {"Level": 3}
        insect = make_insect(character)

        expected_name = "Dragonfly"
        actual_name = insect["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_make_insect_level_3_hp(self):
        character = {"Level": 3}
        insect = make_insect(character)

        expected_hp = 20
        actual_hp = insect["HP"]
        self.assertEqual(expected_hp, actual_hp)

    def test_make_insect_level_3_max_hp(self):
        character = {"Level": 3}
        insect = make_insect(character)

        expected_max_hp = 20
        actual_max_hp = insect["Max HP"]
        self.assertEqual(expected_max_hp, actual_max_hp)

    def test_make_insect_level_3_attack(self):
        character = {"Level": 3}
        insect = make_insect(character)

        expected_attack = 5
        actual_attack = insect["Attack"]
        self.assertEqual(expected_attack, actual_attack)

    def test_make_insect_level_5_name(self):
        character = {"Level": 5}
        insect = make_insect(character)

        expected_name = "Dragonfly"
        actual_name = insect["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_make_insect_level_5_hp(self):
        character = {"Level": 5}
        insect = make_insect(character)

        expected_hp = 20
        actual_hp = insect["HP"]
        self.assertEqual(expected_hp, actual_hp)

    def test_make_insect_level_5_attack(self):
        character = {"Level": 5}
        insect = make_insect(character)

        expected_attack = 5
        actual_attack = insect["Attack"]
        self.assertEqual(expected_attack, actual_attack)
