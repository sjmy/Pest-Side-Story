from unittest import TestCase
from collections.abc import Generator

from creatures_and_items import throw_diatomaceous_earth


class TestThrowDiatomaceousEarth(TestCase):
    def test_throw_diatomaceous_earth_returns_generator(self):
        """
        Test that throw_diatomaceous_earth returns a Generator object.
        """
        throw_earth = throw_diatomaceous_earth()
        self.assertIsInstance(throw_earth, Generator)

    def test_throw_diatomaceous_earth_first_yield(self):
        """
        Test that the first call to next yields 2.
        """
        throw_earth = throw_diatomaceous_earth()
        first_yield = next(throw_earth)
        self.assertEqual(2, first_yield)

    def test_throw_diatomaceous_earth_second_yield(self):
        """
        Test that the second call to next yields 1.
        """
        throw_earth = throw_diatomaceous_earth()
        next(throw_earth)  # Skip first yield
        second_yield = next(throw_earth)
        self.assertEqual(1, second_yield)

    def test_throw_diatomaceous_earth_third_yield(self):
        """
        Test that the third call to next yields 0.
        """
        throw_earth = throw_diatomaceous_earth()
        next(throw_earth)  # Skip first yield
        next(throw_earth)  # Skip second yield
        third_yield = next(throw_earth)
        self.assertEqual(0, third_yield)

    def test_throw_diatomaceous_earth_stop_iteration(self):
        """
        Test that StopIteration is raised after all yields are exhausted.
        """
        throw_earth = throw_diatomaceous_earth()
        next(throw_earth)
        next(throw_earth)
        next(throw_earth)
        with self.assertRaises(StopIteration):
            next(throw_earth)

    def test_throw_diatomaceous_earth_all_yields_in_sequence(self):
        """
        Test that all yields occur in the correct sequence: 2, 1, 0.
        """
        throw_earth = throw_diatomaceous_earth()
        self.assertEqual(2, next(throw_earth))
        self.assertEqual(1, next(throw_earth))
        self.assertEqual(0, next(throw_earth))
        with self.assertRaises(StopIteration):
            next(throw_earth)

    def test_throw_diatomaceous_earth_multiple_instances_independent(self):
        """
        Test that multiple instances of the generator are independent of each other.
        """
        throw_earth_1 = throw_diatomaceous_earth()
        throw_earth_2 = throw_diatomaceous_earth()

        # Advance first generator
        next(throw_earth_1)

        # Second generator should still be at the beginning
        self.assertEqual(2, next(throw_earth_2))
        self.assertEqual(1, next(throw_earth_1))
        self.assertEqual(1, next(throw_earth_2))
