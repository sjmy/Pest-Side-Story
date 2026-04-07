from unittest import TestCase
from game import beneficial_insects
from unittest.mock import patch


class TestBeneficialInsects(TestCase):
    @patch('random.randint', return_value=1)
    def test_random_one_is_true(self, _):
        actual = beneficial_insects()
        self.assertTrue(actual)

    @patch('random.randint', return_value=2)
    def test_random_two_is_false(self, _):
        actual = beneficial_insects()
        self.assertFalse(actual)

    @patch('random.randint', return_value=3)
    def test_random_three_is_false(self, _):
        actual = beneficial_insects()
        self.assertFalse(actual)