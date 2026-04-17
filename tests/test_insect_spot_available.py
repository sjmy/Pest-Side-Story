from unittest import TestCase
from character import insect_spot_available


class TestInsectSpotAvailable(TestCase):
    def test_insect_spot_available_returns_boolean(self):
        """Test that insect_spot_available returns a boolean."""
        character = {"Level": 1, "Beneficial Insects": []}
        result = insect_spot_available(character)
        self.assertIsInstance(result, bool)

    def test_insect_spot_available_level_one_no_insects(self):
        """Test that level 1 character with no insects returns True."""
        character = {"Level": 1, "Beneficial Insects": []}
        actual = insect_spot_available(character)
        self.assertTrue(actual)

    def test_insect_spot_available_level_one_one_insect(self):
        """Test that level 1 character with one insect returns False."""
        character = {"Level": 1, "Beneficial Insects": [{"Name": "Ladybug"}]}
        actual = insect_spot_available(character)
        self.assertFalse(actual)

    def test_insect_spot_available_level_two_no_insects(self):
        """Test that level 2 character with no insects returns True."""
        character = {"Level": 2, "Beneficial Insects": []}
        actual = insect_spot_available(character)
        self.assertTrue(actual)

    def test_insect_spot_available_level_two_one_insect(self):
        """Test that level 2 character with one insect returns True."""
        character = {"Level": 2, "Beneficial Insects": [{"Name": "Ladybug"}]}
        actual = insect_spot_available(character)
        self.assertTrue(actual)

    def test_insect_spot_available_level_two_two_insects(self):
        """Test that level 2 character with two insects returns False."""
        character = {
            "Level": 2,
            "Beneficial Insects": [{"Name": "Ladybug"}, {"Name": "Hoverfly"}],
        }
        actual = insect_spot_available(character)
        self.assertFalse(actual)

    def test_insect_spot_available_level_three_two_insects(self):
        """Test that level 3 character with two insects returns True."""
        character = {
            "Level": 3,
            "Beneficial Insects": [{"Name": "Ladybug"}, {"Name": "Hoverfly"}],
        }
        actual = insect_spot_available(character)
        self.assertTrue(actual)

    def test_insect_spot_available_level_three_three_insects(self):
        """Test that level 3 character with three insects returns False."""
        character = {
            "Level": 3,
            "Beneficial Insects": [
                {"Name": "Ladybug"},
                {"Name": "Hoverfly"},
                {"Name": "Earthworm"},
            ],
        }
        actual = insect_spot_available(character)
        self.assertFalse(actual)

    def test_insect_spot_available_level_five_no_insects(self):
        """Test that level 5 character with no insects returns True."""
        character = {"Level": 5, "Beneficial Insects": []}
        actual = insect_spot_available(character)
        self.assertTrue(actual)

    def test_insect_spot_available_level_five_four_insects(self):
        """Test that level 5 character with four insects returns True."""
        character = {
            "Level": 5,
            "Beneficial Insects": [
                {"Name": "Ladybug"},
                {"Name": "Hoverfly"},
                {"Name": "Earthworm"},
                {"Name": "Bee"},
            ],
        }
        actual = insect_spot_available(character)
        self.assertTrue(actual)

    def test_insect_spot_available_level_five_five_insects(self):
        """Test that level 5 character with five insects returns False."""
        character = {
            "Level": 5,
            "Beneficial Insects": [
                {"Name": "Ladybug"},
                {"Name": "Hoverfly"},
                {"Name": "Earthworm"},
                {"Name": "Bee"},
                {"Name": "Ant"},
            ],
        }
        actual = insect_spot_available(character)
        self.assertFalse(actual)

    def test_insect_spot_available_level_ten_nine_insects(self):
        """Test that level 10 character with nine insects returns True."""
        character = {
            "Level": 10,
            "Beneficial Insects": [
                {"Name": "Insect1"},
                {"Name": "Insect2"},
                {"Name": "Insect3"},
                {"Name": "Insect4"},
                {"Name": "Insect5"},
                {"Name": "Insect6"},
                {"Name": "Insect7"},
                {"Name": "Insect8"},
                {"Name": "Insect9"},
            ],
        }
        actual = insect_spot_available(character)
        self.assertTrue(actual)

    def test_insect_spot_available_level_ten_ten_insects(self):
        """Test that level 10 character with ten insects returns False."""
        character = {
            "Level": 10,
            "Beneficial Insects": [
                {"Name": "Insect1"},
                {"Name": "Insect2"},
                {"Name": "Insect3"},
                {"Name": "Insect4"},
                {"Name": "Insect5"},
                {"Name": "Insect6"},
                {"Name": "Insect7"},
                {"Name": "Insect8"},
                {"Name": "Insect9"},
                {"Name": "Insect10"},
            ],
        }
        actual = insect_spot_available(character)
        self.assertFalse(actual)
