from unittest import TestCase
from text import get_directions_menu


class TestGetDirectionsMenu(TestCase):
    def test_get_directions_menu_returns_dict(self):
        """Test that get_directions_menu returns a dictionary."""
        menu = get_directions_menu()
        self.assertIsInstance(menu, dict)

    def test_get_directions_menu_has_four_keys(self):
        """Test that the menu has exactly 4 keys."""
        menu = get_directions_menu()
        self.assertEqual(len(menu), 4)

    def test_get_directions_menu_has_key_one(self):
        """Test that the menu has key 1."""
        menu = get_directions_menu()
        self.assertIn(1, menu)

    def test_get_directions_menu_has_key_two(self):
        """Test that the menu has key 2."""
        menu = get_directions_menu()
        self.assertIn(2, menu)

    def test_get_directions_menu_has_key_three(self):
        """Test that the menu has key 3."""
        menu = get_directions_menu()
        self.assertIn(3, menu)

    def test_get_directions_menu_has_key_four(self):
        """Test that the menu has key 4."""
        menu = get_directions_menu()
        self.assertIn(4, menu)

    def test_get_directions_menu_key_one_value(self):
        """Test that key 1 is mapped to 'North'."""
        menu = get_directions_menu()
        self.assertEqual(menu[1], "North")

    def test_get_directions_menu_key_two_value(self):
        """Test that key 2 is mapped to 'South'."""
        menu = get_directions_menu()
        self.assertEqual(menu[2], "South")

    def test_get_directions_menu_key_three_value(self):
        """Test that key 3 is mapped to 'East'."""
        menu = get_directions_menu()
        self.assertEqual(menu[3], "East")

    def test_get_directions_menu_key_four_value(self):
        """Test that key 4 is mapped to 'West'."""
        menu = get_directions_menu()
        self.assertEqual(menu[4], "West")

    def test_get_directions_menu_all_values_are_strings(self):
        """Test that all values in the menu are strings."""
        menu = get_directions_menu()
        for key, value in menu.items():
            self.assertIsInstance(value, str)

    def test_get_directions_menu_complete_menu(self):
        """Test the complete expected menu structure."""
        menu = get_directions_menu()
        expected_menu = {1: "North", 2: "South", 3: "East", 4: "West"}
        self.assertEqual(menu, expected_menu)

    def test_get_directions_menu_returns_new_instance(self):
        """Test that each call returns a new dictionary instance."""
        menu1 = get_directions_menu()
        menu2 = get_directions_menu()
        self.assertEqual(menu1, menu2)
        # Verify they are equal in content but may be different objects
        self.assertIsNot(menu1, menu2)

    def test_get_directions_menu_no_extra_keys(self):
        """Test that the menu has no extra keys beyond 1-4."""
        menu = get_directions_menu()
        for key in menu.keys():
            self.assertIn(key, [1, 2, 3, 4])

    def test_get_directions_menu_capitalized_directions(self):
        """Test that all direction values start with a capital letter."""
        menu = get_directions_menu()
        for value in menu.values():
            self.assertTrue(value[0].isupper())
