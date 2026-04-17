from unittest import TestCase
from text import get_attack_menu


class TestGetAttackMenu(TestCase):
    def test_get_attack_menu_returns_dict(self):
        """Test that get_attack_menu returns a dictionary."""
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": []}
        menu = get_attack_menu(character)
        self.assertIsInstance(menu, dict)

    def test_get_attack_menu_character_at_key_one(self):
        """Test that the character is at key 1."""
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": []}
        menu = get_attack_menu(character)
        self.assertEqual(menu[1], character)

    def test_get_attack_menu_empty_items_and_insects(self):
        """Test that menu has only character when both items and insects are empty."""
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": []}
        menu = get_attack_menu(character)
        self.assertEqual(len(menu), 1)
        self.assertEqual(menu[1], character)

    def test_get_attack_menu_single_item(self):
        """Test that a single item is added to the menu."""
        item = {"Name": "Garden Shears", "Attack": 4}
        character = {"Name": "Monty", "Items": [item], "Beneficial Insects": []}
        menu = get_attack_menu(character)
        self.assertEqual(len(menu), 2)
        self.assertEqual(menu[1], character)
        self.assertEqual(menu[2], item)

    def test_get_attack_menu_multiple_items(self):
        """Test that multiple items are added sequentially."""
        item1 = {"Name": "Garden Shears", "Attack": 4}
        item2 = {"Name": "Rake", "Attack": 3}
        character = {"Name": "Monty", "Items": [item1, item2], "Beneficial Insects": []}
        menu = get_attack_menu(character)
        self.assertEqual(len(menu), 3)
        self.assertEqual(menu[1], character)
        self.assertEqual(menu[2], item1)
        self.assertEqual(menu[3], item2)

    def test_get_attack_menu_single_insect(self):
        """Test that a single beneficial insect is added to the menu."""
        insect = {"Name": "Ladybug", "Attack": 2}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": [insect]}
        menu = get_attack_menu(character)
        self.assertEqual(len(menu), 2)
        self.assertEqual(menu[1], character)
        self.assertEqual(menu[2], insect)

    def test_get_attack_menu_multiple_insects(self):
        """Test that multiple beneficial insects are added sequentially."""
        insect1 = {"Name": "Ladybug", "Attack": 2}
        insect2 = {"Name": "Dragonfly", "Attack": 3}
        character = {
            "Name": "Monty",
            "Items": [],
            "Beneficial Insects": [insect1, insect2],
        }
        menu = get_attack_menu(character)
        self.assertEqual(len(menu), 3)
        self.assertEqual(menu[1], character)
        self.assertEqual(menu[2], insect1)
        self.assertEqual(menu[3], insect2)

    def test_get_attack_menu_items_before_insects(self):
        """Test that items are added before insects."""
        item = {"Name": "Garden Shears", "Attack": 4}
        insect = {"Name": "Ladybug", "Attack": 2}
        character = {"Name": "Monty", "Items": [item], "Beneficial Insects": [insect]}
        menu = get_attack_menu(character)
        self.assertEqual(len(menu), 3)
        self.assertEqual(menu[1], character)
        self.assertEqual(menu[2], item)
        self.assertEqual(menu[3], insect)

    def test_get_attack_menu_multiple_items_and_insects(self):
        """Test that multiple items and insects are added in correct order."""
        item1 = {"Name": "Garden Shears", "Attack": 4}
        item2 = {"Name": "Rake", "Attack": 3}
        insect1 = {"Name": "Ladybug", "Attack": 2}
        insect2 = {"Name": "Dragonfly", "Attack": 3}
        character = {
            "Name": "Monty",
            "Items": [item1, item2],
            "Beneficial Insects": [insect1, insect2],
        }
        menu = get_attack_menu(character)
        self.assertEqual(len(menu), 5)
        self.assertEqual(menu[1], character)
        self.assertEqual(menu[2], item1)
        self.assertEqual(menu[3], item2)
        self.assertEqual(menu[4], insect1)
        self.assertEqual(menu[5], insect2)

    def test_get_attack_menu_missing_items_key(self):
        """Test that missing 'Items' key defaults to empty list."""
        character = {"Name": "Monty", "Beneficial Insects": []}
        menu = get_attack_menu(character)
        self.assertEqual(len(menu), 1)
        self.assertEqual(menu[1], character)

    def test_get_attack_menu_missing_insects_key(self):
        """Test that missing 'Beneficial Insects' key defaults to empty list."""
        character = {"Name": "Monty", "Items": []}
        menu = get_attack_menu(character)
        self.assertEqual(len(menu), 1)
        self.assertEqual(menu[1], character)

    def test_get_attack_menu_missing_both_keys(self):
        """Test that missing both keys defaults to empty lists."""
        character = {"Name": "Monty"}
        menu = get_attack_menu(character)
        self.assertEqual(len(menu), 1)
        self.assertEqual(menu[1], character)

    def test_get_attack_menu_keys_are_sequential(self):
        """Test that menu keys are sequential starting from 1."""
        item1 = {"Name": "Garden Shears", "Attack": 4}
        item2 = {"Name": "Rake", "Attack": 3}
        insect = {"Name": "Ladybug", "Attack": 2}
        character = {
            "Name": "Monty",
            "Items": [item1, item2],
            "Beneficial Insects": [insect],
        }
        menu = get_attack_menu(character)
        keys = sorted(menu.keys())
        self.assertEqual(keys, [1, 2, 3, 4])

    def test_get_attack_menu_preserves_item_structure(self):
        """Test that items in the menu preserve their original structure."""
        item = {"Name": "Garden Shears", "Attack": 4}
        character = {"Name": "Monty", "Items": [item], "Beneficial Insects": []}
        menu = get_attack_menu(character)
        self.assertIn("Name", menu[2])
        self.assertIn("Attack", menu[2])
        self.assertEqual(menu[2]["Name"], "Garden Shears")
        self.assertEqual(menu[2]["Attack"], 4)

    def test_get_attack_menu_preserves_insect_structure(self):
        """Test that insects in the menu preserve their original structure."""
        insect = {"Name": "Ladybug", "Attack": 2}
        character = {"Name": "Monty", "Items": [], "Beneficial Insects": [insect]}
        menu = get_attack_menu(character)
        self.assertIn("Name", menu[2])
        self.assertIn("Attack", menu[2])
        self.assertEqual(menu[2]["Name"], "Ladybug")
        self.assertEqual(menu[2]["Attack"], 2)

    def test_get_attack_menu_three_items_two_insects(self):
        """Test a practical scenario with multiple items and insects."""
        item1 = {"Name": "Garden Shears", "Attack": 4}
        item2 = {"Name": "Rake", "Attack": 3}
        item3 = {"Name": "Hoe", "Attack": 2}
        insect1 = {"Name": "Ladybug", "Attack": 2}
        insect2 = {"Name": "Dragonfly", "Attack": 3}
        character = {
            "Name": "Monty",
            "Items": [item1, item2, item3],
            "Beneficial Insects": [insect1, insect2],
        }
        menu = get_attack_menu(character)
        self.assertEqual(len(menu), 6)
        self.assertEqual(menu[2], item1)
        self.assertEqual(menu[3], item2)
        self.assertEqual(menu[4], item3)
        self.assertEqual(menu[5], insect1)
        self.assertEqual(menu[6], insect2)
        self.assertEqual(menu[1], character)
