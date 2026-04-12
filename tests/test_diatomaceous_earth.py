from unittest import TestCase

from game import diatomaceous_earth


class TestDiatomaceousEarth(TestCase):
    def test_diatomaceous_earth(self):
        throw_earth = diatomaceous_earth()
        self.assertEqual(2, next(throw_earth))
        self.assertEqual(1, next(throw_earth))
        self.assertEqual(0, next(throw_earth))
        with self.assertRaises(StopIteration):
            next(throw_earth)
