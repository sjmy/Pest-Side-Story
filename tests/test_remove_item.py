from unittest import TestCase
from character import remove_item
from creatures_and_items import make_garden_shears, make_diatomaceous_earth


class TestRemoveItem(TestCase):
    def test_remove_item_removes_garden_shears(self):
        """Test that remove_item removes garden shears from character's items."""
        character = {"Name": "Gardener", "Items": [make_garden_shears()]}
        item = make_garden_shears()
        remove_item(character, item)

        self.assertEqual(len(character["Items"]), 0)

    def test_remove_item_removes_diatomaceous_earth(self):
        """Test that remove_item removes diatomaceous earth from character's items."""
        item = make_diatomaceous_earth()
        character = {"Name": "Gardener", "Items": [item]}
        remove_item(character, item)

        self.assertEqual(len(character["Items"]), 0)

    def test_remove_item_from_empty_list(self):
        """Test that remove_item handles removal from empty items list gracefully."""
        character = {"Name": "Gardener", "Items": []}
        item = make_garden_shears()
        remove_item(character, item)

        self.assertEqual(len(character["Items"]), 0)

    def test_remove_item_leaves_other_items(self):
        """Test that remove_item only removes the specified item, leaving others."""
        garden_shears = make_garden_shears()
        diatomaceous_earth = make_diatomaceous_earth()
        character = {"Name": "Gardener", "Items": [garden_shears, diatomaceous_earth]}
        remove_item(character, garden_shears)

        self.assertEqual(len(character["Items"]), 1)
        self.assertEqual(character["Items"][0], diatomaceous_earth)

    def test_remove_item_first_of_multiple(self):
        """Test that remove_item correctly removes the first item when multiple exist."""
        garden_shears = make_garden_shears()
        diatomaceous_earth = make_diatomaceous_earth()
        character = {"Name": "Gardener", "Items": [garden_shears, diatomaceous_earth]}
        remove_item(character, garden_shears)

        self.assertNotIn(garden_shears, character["Items"])
        self.assertIn(diatomaceous_earth, character["Items"])

    def test_remove_item_last_of_multiple(self):
        """Test that remove_item correctly removes the last item when multiple exist."""
        garden_shears = make_garden_shears()
        diatomaceous_earth = make_diatomaceous_earth()
        character = {"Name": "Gardener", "Items": [garden_shears, diatomaceous_earth]}
        remove_item(character, diatomaceous_earth)

        self.assertIn(garden_shears, character["Items"])
        self.assertNotIn(diatomaceous_earth, character["Items"])

    def test_remove_item_modifies_character_items_list(self):
        """Test that remove_item modifies the character's Items list in place."""
        character = {"Name": "Gardener", "Items": [make_garden_shears()]}
        original_items_list = character["Items"]
        item = make_garden_shears()
        remove_item(character, item)

        self.assertIs(character["Items"], original_items_list)

    def test_remove_item_does_not_return_value(self):
        """Test that remove_item does not return a value."""
        character = {"Name": "Gardener", "Items": [make_garden_shears()]}
        item = make_garden_shears()
        result = remove_item(character, item)

        self.assertIsNone(result)

    def test_remove_item_with_different_character_names(self):
        """Test that remove_item works with different character names."""
        character = {"Name": "Alice", "Items": [make_garden_shears()]}
        item = make_garden_shears()
        remove_item(character, item)

        self.assertEqual(len(character["Items"]), 0)

    def test_remove_item_duplicate_items(self):
        item_3 = make_garden_shears()
        item2 = make_garden_shears()
        character = {"Name": "Gardener", "Items": [item_3, item2]}
        remove_item(character, item_3)

        self.assertEqual(len(character["Items"]), 1)
        self.assertEqual(character["Items"][0], item2)
