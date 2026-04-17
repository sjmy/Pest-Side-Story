from unittest import TestCase
from character import add_beneficial_insect


class TestAddBeneficialInsect(TestCase):
    def test_add_beneficial_insect_returns_none(self):
        """Test that add_beneficial_insect does not return a value."""
        character = {"Beneficial Insects": []}
        insect = {"Name": "Ladybug", "HP": 10, "Max HP": 10, "Attack": 2}
        result = add_beneficial_insect(character, insect)

        self.assertIsNone(result)

    def test_add_beneficial_insect_adds_single_insect(self):
        """Test that add_beneficial_insect adds a single insect."""
        character = {"Beneficial Insects": []}
        insect = {"Name": "Ladybug", "HP": 10, "Max HP": 10, "Attack": 2}
        add_beneficial_insect(character, insect)

        self.assertEqual(len(character["Beneficial Insects"]), 1)
        self.assertEqual(character["Beneficial Insects"][0], insect)

    def test_add_beneficial_insect_to_existing_insects(self):
        """Test that add_beneficial_insect preserves existing insects."""
        existing_insect = {"Name": "Ladybug", "HP": 10, "Max HP": 10, "Attack": 2}
        character = {"Beneficial Insects": [existing_insect]}
        new_insect = {"Name": "Hoverfly", "HP": 12, "Max HP": 12, "Attack": 4}

        add_beneficial_insect(character, new_insect)

        self.assertEqual(len(character["Beneficial Insects"]), 2)
        self.assertEqual(character["Beneficial Insects"][0], existing_insect)
        self.assertEqual(character["Beneficial Insects"][1], new_insect)

    def test_add_beneficial_insect_modifies_list_in_place(self):
        """Test that add_beneficial_insect modifies the insects list in place."""
        character = {"Beneficial Insects": []}
        original_list = character["Beneficial Insects"]
        insect = {"Name": "Ladybug", "HP": 10, "Max HP": 10, "Attack": 2}

        add_beneficial_insect(character, insect)

        self.assertIs(character["Beneficial Insects"], original_list)

    def test_add_beneficial_insect_with_different_insect_types(self):
        """Test that add_beneficial_insect works with different insect types."""
        character1 = {"Beneficial Insects": []}
        ladybug = {"Name": "Ladybug", "HP": 10, "Max HP": 10, "Attack": 2}
        hoverfly = {"Name": "Hoverfly", "HP": 12, "Max HP": 12, "Attack": 4}
        dragonfly = {"Name": "Dragonfly", "HP": 20, "Max HP": 20, "Attack": 5}

        add_beneficial_insect(character1, ladybug)
        add_beneficial_insect(character1, hoverfly)
        add_beneficial_insect(character1, dragonfly)

        self.assertEqual(character1["Beneficial Insects"][0]["Name"], "Ladybug")
        self.assertEqual(character1["Beneficial Insects"][1]["Name"], "Hoverfly")
        self.assertEqual(character1["Beneficial Insects"][2]["Name"], "Dragonfly")

    def test_add_beneficial_insect_with_partially_filled_list(self):
        """Test that add_beneficial_insect appends to a partially filled list."""
        insect1 = {"Name": "Ladybug", "HP": 10, "Max HP": 11, "Attack": 2}
        insect2 = {"Name": "Hoverfly", "HP": 12, "Max HP": 12, "Attack": 4}
        insect3 = {"Name": "Dragonfly", "HP": 20, "Max HP": 20, "Attack": 5}

        character = {"Beneficial Insects": [insect1, insect2]}
        add_beneficial_insect(character, insect3)

        self.assertEqual(len(character["Beneficial Insects"]), 3)
        self.assertEqual(character["Beneficial Insects"][-1], insect3)

    def test_add_beneficial_insect_duplicate_insects(self):
        """Test that add_beneficial_insect allows adding duplicate insect objects."""
        character = {"Beneficial Insects": []}
        insect = {"Name": "Ladybug", "HP": 10, "Max HP": 10, "Attack": 2}

        add_beneficial_insect(character, insect)
        add_beneficial_insect(character, insect)

        self.assertEqual(len(character["Beneficial Insects"]), 2)
        self.assertIs(character["Beneficial Insects"][0], insect)
        self.assertIs(character["Beneficial Insects"][1], insect)

    def test_add_beneficial_insect_with_minimal_insect_dict(self):
        """Test that add_beneficial_insect works with minimal insect dictionary."""
        character = {"Beneficial Insects": []}
        insect = {"Name": "Bee"}

        add_beneficial_insect(character, insect)

        self.assertEqual(len(character["Beneficial Insects"]), 1)
        self.assertEqual(character["Beneficial Insects"][0], insect)

    def test_add_beneficial_insect_order_preserved(self):
        """Test that add_beneficial_insect preserves the order insects were added."""
        character = {"Beneficial Insects": []}
        insects = [{"Name": f"Insect{i}", "Attack": i} for i in range(1, 6)]

        for insect in insects:
            add_beneficial_insect(character, insect)

        for i, insect in enumerate(insects):
            self.assertEqual(character["Beneficial Insects"][i], insect)
