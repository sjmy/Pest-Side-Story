from unittest import TestCase
from character import remove_beneficial_insect


class TestRemoveBeneficialInsect(TestCase):
    def test_remove_beneficial_insect_returns_none(self):
        """Test that remove_beneficial_insect does not return a value."""
        character = {"Beneficial Insects": [{"Name": "Ladybug", "HP": 0}]}
        insect = {"Name": "Ladybug", "HP": 0}
        result = remove_beneficial_insect(character, insect)

        self.assertIsNone(result)

    def test_remove_beneficial_insect_with_zero_hp(self):
        """Test that remove_beneficial_insect removes insect with 0 HP."""
        insect = {"Name": "Ladybug", "HP": 0}
        character = {"Beneficial Insects": [insect]}
        remove_beneficial_insect(character, insect)

        self.assertEqual(len(character["Beneficial Insects"]), 0)

    def test_remove_beneficial_insect_with_negative_hp(self):
        """Test that remove_beneficial_insect removes insect with negative HP."""
        insect = {"Name": "Hoverfly", "HP": -5}
        character = {"Beneficial Insects": [insect]}
        remove_beneficial_insect(character, insect)

        self.assertEqual(len(character["Beneficial Insects"]), 0)

    def test_remove_beneficial_insect_does_not_remove_positive_hp(self):
        """Test that remove_beneficial_insect does not remove insect with positive HP."""
        insect = {"Name": "Dragonfly", "HP": 5}
        character = {"Beneficial Insects": [insect]}
        remove_beneficial_insect(character, insect)

        self.assertEqual(len(character["Beneficial Insects"]), 1)
        self.assertIn(insect, character["Beneficial Insects"])

    def test_remove_beneficial_insect_does_not_remove_one_hp(self):
        """Test that remove_beneficial_insect does not remove insect with 1 HP."""
        insect = {"Name": "Ladybug", "HP": 1}
        character = {"Beneficial Insects": [insect]}
        remove_beneficial_insect(character, insect)

        self.assertEqual(len(character["Beneficial Insects"]), 1)

    def test_remove_beneficial_insect_from_empty_list(self):
        """Test that remove_beneficial_insect handles empty insect list gracefully."""
        character = {"Beneficial Insects": []}
        insect = {"Name": "Ladybug", "HP": 0}
        remove_beneficial_insect(character, insect)

        self.assertEqual(len(character["Beneficial Insects"]), 0)

    def test_remove_beneficial_insect_removes_correct_insect(self):
        """Test that remove_beneficial_insect removes the correct insect from multiple."""
        ladybug = {"Name": "Ladybug", "HP": 0}
        hoverfly = {"Name": "Hoverfly", "HP": 10}
        character = {"Beneficial Insects": [ladybug, hoverfly]}
        remove_beneficial_insect(character, ladybug)

        self.assertEqual(len(character["Beneficial Insects"]), 1)
        self.assertEqual(character["Beneficial Insects"][0], hoverfly)

    def test_remove_beneficial_insect_name_must_match(self):
        """Test that remove_beneficial_insect requires name matching."""
        insect1 = {"Name": "Ladybug", "HP": 0}
        insect2 = {"Name": "Hoverfly", "HP": 0}
        character = {"Beneficial Insects": [insect1]}
        remove_beneficial_insect(character, insect2)

        self.assertEqual(len(character["Beneficial Insects"]), 1)
        self.assertIn(insect1, character["Beneficial Insects"])

    def test_remove_beneficial_insect_leaves_alive_insects(self):
        """Test that remove_beneficial_insect only removes dead insects among multiple."""
        dead_insect = {"Name": "Ladybug", "HP": 0}
        alive_insect1 = {"Name": "Hoverfly", "HP": 10}
        alive_insect2 = {"Name": "Dragonfly", "HP": 15}
        character = {"Beneficial Insects": [dead_insect, alive_insect1, alive_insect2]}
        remove_beneficial_insect(character, dead_insect)

        self.assertEqual(len(character["Beneficial Insects"]), 2)
        self.assertIn(alive_insect1, character["Beneficial Insects"])
        self.assertIn(alive_insect2, character["Beneficial Insects"])

    def test_remove_beneficial_insect_modifies_list_in_place(self):
        """Test that remove_beneficial_insect modifies the insects list in place."""
        character = {"Beneficial Insects": [{"Name": "Ladybug", "HP": 0}]}
        original_list = character["Beneficial Insects"]
        insect = {"Name": "Ladybug", "HP": 0}
        remove_beneficial_insect(character, insect)

        self.assertIs(character["Beneficial Insects"], original_list)

    def test_remove_beneficial_insect_breaks_after_first_match(self):
        """Test that remove_beneficial_insect stops after removing first match."""
        insect1 = {"Name": "Ladybug", "HP": 0}
        insect2 = {"Name": "Ladybug", "HP": 0}
        character = {"Beneficial Insects": [insect1, insect2]}
        remove_beneficial_insect(character, insect1)

        self.assertEqual(len(character["Beneficial Insects"]), 1)

    def test_remove_beneficial_insect_with_negative_one_hp(self):
        """Test that remove_beneficial_insect removes insect with -1 HP."""
        insect = {"Name": "Ladybug", "HP": -1}
        character = {"Beneficial Insects": [insect]}
        remove_beneficial_insect(character, insect)

        self.assertEqual(len(character["Beneficial Insects"]), 0)

    def test_remove_beneficial_insect_with_large_negative_hp(self):
        """Test that remove_beneficial_insect removes insect with large negative HP."""
        insect = {"Name": "Hoverfly", "HP": -100}
        character = {"Beneficial Insects": [insect]}
        remove_beneficial_insect(character, insect)

        self.assertEqual(len(character["Beneficial Insects"]), 0)

    def test_remove_beneficial_insect_preserves_other_insects(self):
        """Test that removing one insect preserves all others."""
        insects = [
            {"Name": "Ladybug", "HP": 0},
            {"Name": "Hoverfly", "HP": 10},
            {"Name": "Dragonfly", "HP": 15},
            {"Name": "Lacewing", "HP": 8},
        ]
        character = {"Beneficial Insects": insects[:]}
        remove_beneficial_insect(character, insects[0])

        self.assertEqual(len(character["Beneficial Insects"]), 3)
        self.assertEqual(character["Beneficial Insects"][0], insects[1])
        self.assertEqual(character["Beneficial Insects"][1], insects[2])
        self.assertEqual(character["Beneficial Insects"][2], insects[3])
