from unittest import TestCase
from creatures_and_items import make_aphid


class TestMakeAphid(TestCase):
    def test_make_aphid_type(self):
        aphid = make_aphid()
        self.assertIsInstance(aphid, dict)

    def test_make_aphid_keys(self):
        aphid = make_aphid()

        self.assertIn("Name", aphid)
        self.assertIn("HP", aphid)
        self.assertIn("Max HP", aphid)
        self.assertIn("Attack", aphid)

    def test_make_aphid_name(self):
        aphid = make_aphid()

        expected_name = "Aphid"
        actual_name = aphid["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_make_aphid_hp(self):
        aphid = make_aphid()

        expected_hp = 1
        actual_hp = aphid["HP"]
        self.assertEqual(expected_hp, actual_hp)

    def test_make_aphid_max_hp(self):
        aphid = make_aphid()

        expected_max_hp = 1
        actual_max_hp = aphid["Max HP"]
        self.assertEqual(expected_max_hp, actual_max_hp)

    def test_make_aphid_attack(self):
        aphid = make_aphid()

        expected_attack = 0
        actual_attack = aphid["Attack"]
        self.assertEqual(expected_attack, actual_attack)
