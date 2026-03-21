from unittest import TestCase
from game import check_for_foes
from unittest.mock import patch


class TestCheckForFoes(TestCase):
    @patch('random.randint', return_value=1)
    def test_random_one_is_true(self, _):
        actual = check_for_foes()
        self.assertTrue(actual)

    @patch('random.randint', return_value=2)
    def test_random_two_is_false(self, _):
        actual = check_for_foes()
        self.assertFalse(actual)

    @patch('random.randint', return_value=3)
    def test_random_three_is_false(self, _):
        actual = check_for_foes()
        self.assertFalse(actual)

    @patch('random.randint', return_value=4)
    def test_random_four_is_false(self, _):
        actual = check_for_foes()
        self.assertFalse(actual)