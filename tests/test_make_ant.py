from unittest import TestCase
from creatures_and_items import make_ant


class TestMakeAnt(TestCase):
    def test_make_ant_type(self):
        character = {"Level": 1}
        ant = make_ant(character)
        self.assertIsInstance(ant, dict)

    def test_make_ant_keys(self):
        character = {"Level": 1}
        ant = make_ant(character)

        self.assertIn("Name", ant)
        self.assertIn("HP", ant)
        self.assertIn("Max HP", ant)
        self.assertIn("Attack", ant)

    def test_make_ant_level_1_name(self):
        character = {"Level": 1}
        ant = make_ant(character)

        expected_name = "Farmer Ant"
        actual_name = ant["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_make_ant_level_1_hp(self):
        character = {"Level": 1}
        ant = make_ant(character)

        expected_hp = 4
        actual_hp = ant["HP"]
        self.assertEqual(expected_hp, actual_hp)

    def test_make_ant_level_1_max_hp(self):
        character = {"Level": 1}
        ant = make_ant(character)

        expected_max_hp = 4
        actual_max_hp = ant["Max HP"]
        self.assertEqual(expected_max_hp, actual_max_hp)

    def test_make_ant_level_1_attack(self):
        character = {"Level": 1}
        ant = make_ant(character)

        expected_attack = 2
        actual_attack = ant["Attack"]
        self.assertEqual(expected_attack, actual_attack)

    def test_make_ant_level_2_name(self):
        character = {"Level": 2}
        ant = make_ant(character)

        expected_name = "Soldier Ant"
        actual_name = ant["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_make_ant_level_2_hp(self):
        character = {"Level": 2}
        ant = make_ant(character)

        expected_hp = 7
        actual_hp = ant["HP"]
        self.assertEqual(expected_hp, actual_hp)

    def test_make_ant_level_2_max_hp(self):
        character = {"Level": 2}
        ant = make_ant(character)

        expected_max_hp = 7
        actual_max_hp = ant["Max HP"]
        self.assertEqual(expected_max_hp, actual_max_hp)

    def test_make_ant_level_2_attack(self):
        character = {"Level": 2}
        ant = make_ant(character)

        expected_attack = 3
        actual_attack = ant["Attack"]
        self.assertEqual(expected_attack, actual_attack)

    def test_make_ant_level_3_name(self):
        character = {"Level": 3}
        ant = make_ant(character)

        expected_name = "Queen's Guard Ant"
        actual_name = ant["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_make_ant_level_3_hp(self):
        character = {"Level": 3}
        ant = make_ant(character)

        expected_hp = 10
        actual_hp = ant["HP"]
        self.assertEqual(expected_hp, actual_hp)

    def test_make_ant_level_3_max_hp(self):
        character = {"Level": 3}
        ant = make_ant(character)

        expected_max_hp = 10
        actual_max_hp = ant["Max HP"]
        self.assertEqual(expected_max_hp, actual_max_hp)

    def test_make_ant_level_3_attack(self):
        character = {"Level": 3}
        ant = make_ant(character)

        expected_attack = 5
        actual_attack = ant["Attack"]
        self.assertEqual(expected_attack, actual_attack)

    def test_make_ant_level_greater_than_3_name(self):
        character = {"Level": 5}
        ant = make_ant(character)

        expected_name = "Queen's Guard Ant"
        actual_name = ant["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_make_ant_level_greater_than_3_hp(self):
        character = {"Level": 5}
        ant = make_ant(character)

        expected_hp = 10
        actual_hp = ant["HP"]
        self.assertEqual(expected_hp, actual_hp)

    def test_make_ant_level_greater_than_3_max_hp(self):
        character = {"Level": 5}
        ant = make_ant(character)

        expected_max_hp = 10
        actual_max_hp = ant["Max HP"]
        self.assertEqual(expected_max_hp, actual_max_hp)

    def test_make_ant_level_greater_than_3_attack(self):
        character = {"Level": 5}
        ant = make_ant(character)

        expected_attack = 5
        actual_attack = ant["Attack"]
        self.assertEqual(expected_attack, actual_attack)
