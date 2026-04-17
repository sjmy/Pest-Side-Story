from unittest import TestCase
from io import StringIO
from collections.abc import Generator
from unittest.mock import patch
from character import print_status


class TestPrintStatus(TestCase):
    def setUp(self):
        """Set up a valid character for testing."""
        self.valid_character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 5,
            "Max HP": 10,
            "XP": 3,
            "Items": [],
            "Beneficial Insects": [],
        }

    def test_print_status_returns_generator(self):
        """Test that print_status returns a Generator object."""
        generator = print_status(self.valid_character)
        self.assertIsInstance(generator, Generator)

    def test_print_status_yields_values(self):
        """Test that the generator yields values when iterated."""
        generator = print_status(self.valid_character)
        yields = []
        for _ in generator:
            yields.append(True)
        self.assertGreater(len(yields), 0)

    def test_print_status_missing_name_key(self):
        """Test that ValueError is raised when 'Name' key is missing."""
        character = {
            "Level": 1,
            "HP": 5,
            "Max HP": 10,
            "XP": 0,
            "Items": [],
            "Beneficial Insects": [],
        }
        with self.assertRaises(ValueError):
            generator = print_status(character)
            next(generator)

    def test_print_status_missing_level_key(self):
        """Test that ValueError is raised when 'Level' key is missing."""
        character = {
            "Name": "Monty",
            "HP": 5,
            "Max HP": 10,
            "XP": 0,
            "Items": [],
            "Beneficial Insects": [],
        }
        with self.assertRaises(ValueError):
            generator = print_status(character)
            next(generator)

    def test_print_status_missing_hp_key(self):
        """Test that ValueError is raised when 'HP' key is missing."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "Max HP": 10,
            "XP": 0,
            "Items": [],
            "Beneficial Insects": [],
        }
        with self.assertRaises(ValueError):
            generator = print_status(character)
            next(generator)

    def test_print_status_missing_max_hp_key(self):
        """Test that ValueError is raised when 'Max HP' key is missing."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 5,
            "XP": 0,
            "Items": [],
            "Beneficial Insects": [],
        }
        with self.assertRaises(ValueError):
            generator = print_status(character)
            next(generator)

    def test_print_status_missing_xp_key(self):
        """Test that ValueError is raised when 'XP' key is missing."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 5,
            "Max HP": 10,
            "Items": [],
            "Beneficial Insects": [],
        }
        with self.assertRaises(ValueError):
            generator = print_status(character)
            next(generator)

    def test_print_status_missing_items_key(self):
        """Test that ValueError is raised when 'Items' key is missing."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 5,
            "Max HP": 10,
            "XP": 0,
            "Beneficial Insects": [],
        }
        with self.assertRaises(ValueError):
            generator = print_status(character)
            next(generator)

    def test_print_status_missing_beneficial_insects_key(self):
        """Test that ValueError is raised when 'Beneficial Insects' key is missing."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 5,
            "Max HP": 10,
            "XP": 0,
            "Items": [],
        }
        with self.assertRaises(ValueError):
            generator = print_status(character)
            next(generator)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_contains_status_label(self, mock_output):
        """Test that the status label is printed."""
        generator = print_status(self.valid_character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("STATUS", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_contains_character_name(self, mock_output):
        """Test that the character's name is printed."""
        generator = print_status(self.valid_character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("Monty", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_contains_level(self, mock_output):
        """Test that the character's level is printed."""
        generator = print_status(self.valid_character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("Level", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_contains_hp(self, mock_output):
        """Test that the character's HP is printed."""
        generator = print_status(self.valid_character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("HP", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_contains_xp(self, mock_output):
        """Test that the character's XP is printed."""
        generator = print_status(self.valid_character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("XP", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_level_one_xp_to_next(self, mock_output):
        """Test that level 1 character shows XP to next level."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 5,
            "Max HP": 10,
            "XP": 3,
            "Items": [],
            "Beneficial Insects": [],
        }
        generator = print_status(character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("XP to next level", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_level_two_xp_to_next(self, mock_output):
        """Test that level 2 character shows XP to next level."""
        character = {
            "Name": "Monty",
            "Level": 2,
            "HP": 5,
            "Max HP": 10,
            "XP": 10,
            "Items": [],
            "Beneficial Insects": [],
        }
        generator = print_status(character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("XP to next level", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_max_level(self, mock_output):
        """Test that max level character shows Max level message."""
        character = {
            "Name": "Monty",
            "Level": 3,
            "HP": 5,
            "Max HP": 10,
            "XP": 50,
            "Items": [],
            "Beneficial Insects": [],
        }
        generator = print_status(character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("Max level", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_with_single_item(self, mock_output):
        """Test printing status with a single item."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 5,
            "Max HP": 10,
            "XP": 3,
            "Items": [{"Name": "Garden Shears", "Attack": 4}],
            "Beneficial Insects": [],
        }
        generator = print_status(character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("ITEMS", output)
        self.assertIn("Garden Shears", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_with_multiple_items(self, mock_output):
        """Test printing status with multiple items."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 5,
            "Max HP": 10,
            "XP": 3,
            "Items": [
                {"Name": "Garden Shears", "Attack": 4},
                {"Name": "Rake", "Attack": 3},
            ],
            "Beneficial Insects": [],
        }
        generator = print_status(character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("Garden Shears", output)
        self.assertIn("Rake", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_with_diatomaceous_earth(self, mock_output):
        """Test printing status with Diatomaceous Earth item."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 5,
            "Max HP": 10,
            "XP": 3,
            "Items": [{"Name": "Diatomaceous Earth", "Attack": 2, "Remaining": 3}],
            "Beneficial Insects": [],
        }
        generator = print_status(character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("Diatomaceous Earth", output)
        self.assertIn("Remaining uses", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_with_single_insect(self, mock_output):
        """Test printing status with a single beneficial insect."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 5,
            "Max HP": 10,
            "XP": 3,
            "Items": [],
            "Beneficial Insects": [
                {"Name": "Ladybug", "HP": 3, "Max HP": 3, "Attack": 2}
            ],
        }
        generator = print_status(character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("BENEFICIAL INSECT FRIENDS", output)
        self.assertIn("Ladybug", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_with_multiple_insects(self, mock_output):
        """Test printing status with multiple beneficial insects."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 5,
            "Max HP": 10,
            "XP": 3,
            "Items": [],
            "Beneficial Insects": [
                {"Name": "Ladybug", "HP": 3, "Max HP": 3, "Attack": 2},
                {"Name": "Dragonfly", "HP": 5, "Max HP": 5, "Attack": 3},
            ],
        }
        generator = print_status(character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("Ladybug", output)
        self.assertIn("Dragonfly", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_with_items_and_insects(self, mock_output):
        """Test printing status with both items and beneficial insects."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 5,
            "Max HP": 10,
            "XP": 3,
            "Items": [{"Name": "Garden Shears", "Attack": 4}],
            "Beneficial Insects": [
                {"Name": "Ladybug", "HP": 3, "Max HP": 3, "Attack": 2}
            ],
        }
        generator = print_status(character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        self.assertIn("ITEMS", output)
        self.assertIn("BENEFICIAL INSECT FRIENDS", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_contains_ansi_codes(self, mock_output):
        """Test that ANSI colour codes are included."""
        generator = print_status(self.valid_character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        # Check for ANSI escape sequences
        self.assertTrue("[" in output or "\x1b" in output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_full_hp(self, mock_output):
        """Test printing status when HP is full."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 10,
            "Max HP": 10,
            "XP": 3,
            "Items": [],
            "Beneficial Insects": [],
        }
        generator = print_status(character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        # Check for HP value with slash (accounting for ANSI codes)
        self.assertIn("10", output)
        self.assertIn("/", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_status_no_items_no_insects_section(self, mock_output):
        """Test that ITEMS and INSECTS sections don't appear when empty."""
        character = {
            "Name": "Monty",
            "Level": 1,
            "HP": 5,
            "Max HP": 10,
            "XP": 3,
            "Items": [],
            "Beneficial Insects": [],
        }
        generator = print_status(character)
        for _ in generator:
            pass
        output = mock_output.getvalue()
        # ITEMS and BENEFICIAL INSECT FRIENDS should not appear
        lines = output.split("ITEMS")
        self.assertEqual(len(lines), 1)  # Only 1 part means no ITEMS section
