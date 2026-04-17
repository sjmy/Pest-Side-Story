from unittest import TestCase
from io import StringIO
from unittest.mock import patch
from text import print_directions_menu


class TestPrintDirectionsMenu(TestCase):
    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_contains_prompt(self, mock_output):
        """Test that the prompt is printed."""
        menu = {1: "North", 2: "South", 3: "East", 4: "West"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("Where would you like to go?", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_contains_north(self, mock_output):
        """Test that North is printed."""
        menu = {1: "North", 2: "South", 3: "East", 4: "West"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("North", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_contains_south(self, mock_output):
        """Test that South is printed."""
        menu = {1: "North", 2: "South", 3: "East", 4: "West"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("South", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_contains_east(self, mock_output):
        """Test that East is printed."""
        menu = {1: "North", 2: "South", 3: "East", 4: "West"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("East", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_contains_west(self, mock_output):
        """Test that West is printed."""
        menu = {1: "North", 2: "South", 3: "East", 4: "West"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("West", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_contains_all_numbers(self, mock_output):
        """Test that all menu numbers are printed."""
        menu = {1: "North", 2: "South", 3: "East", 4: "West"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("1.", output)
        self.assertIn("2.", output)
        self.assertIn("3.", output)
        self.assertIn("4.", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_contains_tabs(self, mock_output):
        """Test that tabs are used for formatting."""
        menu = {1: "North"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("\t", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_empty_dict(self, mock_output):
        """Test that the prompt is still printed for empty menu."""
        menu = {}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("Where would you like to go?", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_single_option(self, mock_output):
        """Test printing a menu with one option."""
        menu = {1: "North"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("Where would you like to go?", output)
        self.assertIn("1.", output)
        self.assertIn("North", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_number_one_north(self, mock_output):
        """Test that number 1 is associated with North."""
        menu = {1: "North", 2: "South"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        lines = output.split("\n")
        # Find the line with "1." and check if it contains "North"
        number_one_line = [line for line in lines if "1." in line][0]
        self.assertIn("North", number_one_line)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_number_two_south(self, mock_output):
        """Test that number 2 is associated with South."""
        menu = {1: "North", 2: "South"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        lines = output.split("\n")
        # Find the line with "2." and check if it contains "South"
        number_two_line = [line for line in lines if "2." in line][0]
        self.assertIn("South", number_two_line)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_formatting(self, mock_output):
        """Test the complete formatting of the menu."""
        menu = {1: "North"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        # Check for the format: \t{number}. {direction}
        self.assertIn("\t1. North", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_all_four_directions_formatted(self, mock_output):
        """Test formatting for all four directions."""
        menu = {1: "North", 2: "South", 3: "East", 4: "West"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("\t1. North", output)
        self.assertIn("\t2. South", output)
        self.assertIn("\t3. East", output)
        self.assertIn("\t4. West", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_prompt_at_start(self, mock_output):
        """Test that the prompt appears before the menu items."""
        menu = {1: "North"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        prompt_index = output.find("Where would you like to go?")
        menu_item_index = output.find("1. North")
        self.assertLess(prompt_index, menu_item_index)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_directions_menu_custom_values(self, mock_output):
        """Test printing with custom direction values."""
        menu = {1: "Up", 2: "Down"}
        print_directions_menu(menu)
        output = mock_output.getvalue()
        self.assertIn("Up", output)
        self.assertIn("Down", output)
        self.assertIn("\t1. Up", output)
        self.assertIn("\t2. Down", output)
