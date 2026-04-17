from unittest import TestCase
from creatures_and_items import there_are_items
from unittest.mock import patch


class TestThereAreItems(TestCase):
    @patch("creatures_and_items.random.randint", return_value=1)
    def test_random_one_with_zero_items_is_true(self, _):
        character = {"Items": []}
        actual = there_are_items(character)
        self.assertTrue(actual)

    @patch("creatures_and_items.random.randint", return_value=2)
    def test_random_two_with_zero_items_is_true(self, _):
        character = {"Items": []}
        actual = there_are_items(character)
        self.assertTrue(actual)

    @patch("creatures_and_items.random.randint", return_value=3)
    def test_random_three_with_zero_items_is_false(self, _):
        character = {"Items": []}
        actual = there_are_items(character)
        self.assertFalse(actual)

    @patch("creatures_and_items.random.randint", return_value=1)
    def test_random_one_with_one_item_is_true(self, _):
        character = {"Items": ["Diatomaceous Earth"]}
        actual = there_are_items(character)
        self.assertTrue(actual)

    @patch("creatures_and_items.random.randint", return_value=2)
    def test_random_two_with_one_item_is_true(self, _):
        character = {"Items": ["Garden Shears"]}
        actual = there_are_items(character)
        self.assertTrue(actual)

    @patch("creatures_and_items.random.randint", return_value=3)
    def test_random_three_with_one_item_is_false(self, _):
        character = {"Items": ["Water Bucket"]}
        actual = there_are_items(character)
        self.assertFalse(actual)

    def test_two_or_more_items_is_false_no_random(self):
        character = {"Items": ["Diatomaceous Earth", "Garden Shears"]}
        actual = there_are_items(character)
        self.assertFalse(actual)

    def test_three_items_is_false_no_random(self):
        character = {"Items": ["Diatomaceous Earth", "Garden Shears", "Water Bucket"]}
        actual = there_are_items(character)
        self.assertFalse(actual)
