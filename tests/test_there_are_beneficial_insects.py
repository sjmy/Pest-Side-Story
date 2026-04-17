from unittest import TestCase
from creatures_and_items import there_are_beneficial_insects
from unittest.mock import patch


class TestThereAreBeneficialInsects(TestCase):
    @patch("creatures_and_items.random.randint", return_value=1)
    def test_random_one_is_true(self, _):
        actual = there_are_beneficial_insects()
        self.assertTrue(actual)

    @patch("creatures_and_items.random.randint", return_value=2)
    def test_random_two_is_false(self, _):
        actual = there_are_beneficial_insects()
        self.assertFalse(actual)

    @patch("creatures_and_items.random.randint", return_value=3)
    def test_random_three_is_false(self, _):
        actual = there_are_beneficial_insects()
        self.assertFalse(actual)
