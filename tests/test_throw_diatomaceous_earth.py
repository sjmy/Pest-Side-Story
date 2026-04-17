from unittest import TestCase

from creatures_and_items import throw_diatomaceous_earth


class TestThrowDiatomaceousEarth(TestCase):
    def test_throw_diatomaceous_earth(self):
        throw_earth = throw_diatomaceous_earth()
        self.assertEqual(2, next(throw_earth))
        self.assertEqual(1, next(throw_earth))
        self.assertEqual(0, next(throw_earth))
        with self.assertRaises(StopIteration):
            next(throw_earth)
