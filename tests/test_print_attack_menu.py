from unittest import TestCase
from io import StringIO
from unittest.mock import patch
from text import print_attack_menu


class TestPrintAttackMenu(TestCase):
    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_contains_prompt(self, mock_output):
        """Test that the prompt is printed."""
        menu = {1: {"Name": "Character"}}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("Choose attack:", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_option_one_uses_fists(self, mock_output):
        """Test that option 1 prints 'Use Fists'."""
        menu = {1: {"Name": "Character"}}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("Use Fists", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_option_one_formatted(self, mock_output):
        """Test that option 1 is properly formatted."""
        menu = {1: {"Name": "Character"}}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("\t1. Use Fists", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_single_item(self, mock_output):
        """Test printing a menu with a single item."""
        item = {"Name": "Garden Shears"}
        menu = {1: {"Name": "Character"}, 2: item}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("Choose attack:", output)
        self.assertIn("Use Fists", output)
        self.assertIn("Garden Shears Attack", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_item_formatted(self, mock_output):
        """Test that items are properly formatted."""
        item = {"Name": "Garden Shears"}
        menu = {1: {"Name": "Character"}, 2: item}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("\t2. Garden Shears Attack", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_multiple_items(self, mock_output):
        """Test printing a menu with multiple items."""
        item1 = {"Name": "Garden Shears"}
        item2 = {"Name": "Rake"}
        menu = {1: {"Name": "Character"}, 2: item1, 3: item2}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("Garden Shears Attack", output)
        self.assertIn("Rake Attack", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_multiple_items_formatted(self, mock_output):
        """Test that multiple items are properly formatted."""
        item1 = {"Name": "Garden Shears"}
        item2 = {"Name": "Rake"}
        menu = {1: {"Name": "Character"}, 2: item1, 3: item2}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("\t2. Garden Shears Attack", output)
        self.assertIn("\t3. Rake Attack", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_with_insects(self, mock_output):
        """Test printing a menu with insects."""
        insect = {"Name": "Ladybug"}
        menu = {1: {"Name": "Character"}, 2: insect}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("Ladybug Attack", output)
        self.assertIn("\t2. Ladybug Attack", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_items_and_insects(self, mock_output):
        """Test printing a menu with both items and insects."""
        item = {"Name": "Garden Shears"}
        insect = {"Name": "Ladybug"}
        menu = {1: {"Name": "Character"}, 2: item, 3: insect}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("Use Fists", output)
        self.assertIn("Garden Shears Attack", output)
        self.assertIn("Ladybug Attack", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_contains_tabs(self, mock_output):
        """Test that tabs are used for formatting."""
        menu = {1: {"Name": "Character"}}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("\t", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_contains_numbers(self, mock_output):
        """Test that menu numbers are printed."""
        item1 = {"Name": "Garden Shears"}
        item2 = {"Name": "Rake"}
        menu = {1: {"Name": "Character"}, 2: item1, 3: item2}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("1.", output)
        self.assertIn("2.", output)
        self.assertIn("3.", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_attack_word_for_items(self, mock_output):
        """Test that ' Attack' is appended to item names."""
        item = {"Name": "Garden Shears"}
        menu = {1: {"Name": "Character"}, 2: item}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        # Should contain "Attack" for the item
        lines = output.split("\n")
        item_lines = [line for line in lines if "Garden Shears" in line]
        self.assertTrue(any("Attack" in line for line in item_lines))

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_fists_no_attack_word(self, mock_output):
        """Test that 'Use Fists' does not have ' Attack' appended."""
        menu = {1: {"Name": "Character"}}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        # Should contain "Use Fists" but not "Fists Attack"
        self.assertIn("Use Fists", output)
        self.assertNotIn("Fists Attack", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_three_options(self, mock_output):
        """Test a practical scenario with fists, item, and insect."""
        item = {"Name": "Garden Shears"}
        insect = {"Name": "Ladybug"}
        menu = {1: {"Name": "Character"}, 2: item, 3: insect}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("\t1. Use Fists", output)
        self.assertIn("\t2. Garden Shears Attack", output)
        self.assertIn("\t3. Ladybug Attack", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_prompt_at_start(self, mock_output):
        """Test that the prompt appears before the options."""
        menu = {1: {"Name": "Character"}}
        print_attack_menu(menu)
        output = mock_output.getvalue()
        prompt_index = output.find("Choose attack:")
        option_index = output.find("1. Use Fists")
        self.assertLess(prompt_index, option_index)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_attack_menu_many_options(self, mock_output):
        """Test printing a menu with many options."""
        menu = {
            1: {"Name": "Character"},
            2: {"Name": "Garden Shears"},
            3: {"Name": "Rake"},
            4: {"Name": "Hoe"},
            5: {"Name": "Ladybug"},
            6: {"Name": "Dragonfly"},
        }
        print_attack_menu(menu)
        output = mock_output.getvalue()
        for i in range(1, 7):
            self.assertIn(f"{i}.", output)
