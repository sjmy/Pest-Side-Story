from unittest import TestCase
from creatures_and_items import get_item, make_garden_shears, make_diatomaceous_earth


class TestGetItem(TestCase):
    def test_get_item_adds_garden_shears_when_no_items(self):
        character = {"Name": "Gardener", "Items": []}
        get_item(character)

        expected_name = "Garden Shears"
        actual_name = character["Items"][0]["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_get_item_adds_diatomaceous_earth_when_has_garden_shears(self):
        character = {"Name": "Gardener", "Items": [make_garden_shears()]}
        get_item(character)

        expected_name = "Diatomaceous Earth"
        actual_name = character["Items"][1]["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_get_item_does_not_add_when_has_both_items(self):
        character = {
            "Name": "Gardener",
            "Items": [make_garden_shears(), make_diatomaceous_earth()],
        }
        initial_item_count = len(character["Items"])
        get_item(character)

        final_item_count = len(character["Items"])
        self.assertEqual(initial_item_count, final_item_count)

    def test_get_item_modifies_character_items_list(self):
        character = {"Name": "Gardener", "Items": []}
        original_items_list = character["Items"]
        get_item(character)

        self.assertIs(character["Items"], original_items_list)

    def test_get_item_garden_shears_has_required_keys(self):
        character = {"Name": "Gardener", "Items": []}
        get_item(character)

        garden_shears = character["Items"][0]
        self.assertIn("Name", garden_shears)
        self.assertIn("Attack", garden_shears)

    def test_get_item_diatomaceous_earth_has_required_keys(self):
        character = {"Name": "Gardener", "Items": [make_garden_shears()]}
        get_item(character)

        diatomaceous_earth = character["Items"][1]
        self.assertIn("Name", diatomaceous_earth)
        self.assertIn("Attack", diatomaceous_earth)
        self.assertIn("Remaining", diatomaceous_earth)
        self.assertIn("Throw", diatomaceous_earth)
