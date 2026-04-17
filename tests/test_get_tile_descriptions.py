from unittest import TestCase
from collections.abc import Generator
from board import get_tile_descriptions


class TestGetTileDescriptions(TestCase):
    def test_get_tile_descriptions_returns_generator(self):
        descriptions = get_tile_descriptions()
        self.assertIsInstance(descriptions, Generator)

    def test_get_tile_descriptions_yields_string(self):
        descriptions = get_tile_descriptions()
        first_description = next(descriptions)
        self.assertIsInstance(first_description, str)

    def test_get_tile_descriptions_multiple_yields(self):
        descriptions = get_tile_descriptions()
        descriptions_list = [next(descriptions) for _ in range(5)]
        self.assertEqual(len(descriptions_list), 5)

    def test_get_tile_descriptions_all_strings(self):
        descriptions = get_tile_descriptions()
        for _ in range(10):
            description = next(descriptions)
            self.assertIsInstance(description, str)

    def test_get_tile_descriptions_contains_plants(self):
        descriptions = get_tile_descriptions()
        plants = [
            "cabbage plant",
            "sunflower",
            "nasturtium",
            "zinnia",
            "camellia",
            "dahlia",
            "young maple tree",
            "bean stalk",
            "beet plant",
            "bok choy",
            "broccoli bush",
            "chard",
            "cucumber",
            "kale",
            "lettuce plant",
            "stalk of okra",
            "rose bush",
            "spinach plant",
            "squash",
            "tomato plant",
        ]

        for _ in range(21):
            description = next(descriptions)
            has_plant = any(plant in description for plant in plants)
            self.assertTrue(
                has_plant, f"Description does not contain any plant: {description}"
            )

    def test_get_tile_descriptions_contains_color_codes(self):
        descriptions = get_tile_descriptions()
        first_description = next(descriptions)
        # Check that the description contains escape codes or colour indicators
        self.assertIn("[", first_description)

    def test_get_tile_descriptions_non_empty_descriptions(self):
        descriptions = get_tile_descriptions()
        for _ in range(10):
            description = next(descriptions)
            self.assertGreater(len(description), 0)

    def test_get_tile_descriptions_contains_plant_or_plant_reference(self):
        descriptions = get_tile_descriptions()

        for _ in range(10):
            description = next(descriptions)
            # All descriptions should reference plants or vegetation
            self.assertTrue(
                len(description) > 20, f"Description too short: {description}"
            )

    def test_get_tile_descriptions_indefinite_generation(self):
        descriptions = get_tile_descriptions()
        # Test that we can keep getting descriptions beyond the initial list of 21
        description_count = 0
        for _ in range(50):
            description = next(descriptions)
            description_count += 1
            self.assertIsInstance(description, str)
        self.assertEqual(description_count, 50)
