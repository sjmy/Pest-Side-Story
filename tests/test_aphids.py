from unittest import TestCase
from game import aphids
from unittest.mock import patch


class TestAphids(TestCase):
    @patch('random.randint', return_value=1)
    def test_random_one_is_true(self, _):
        actual = aphids()
        self.assertTrue(actual)

    @patch('random.randint', return_value=2)
    def test_random_two_is_false(self, _):
        actual = aphids()
        self.assertFalse(actual)
