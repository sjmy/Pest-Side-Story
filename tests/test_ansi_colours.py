from unittest import TestCase
from colours import ansi_colours


class TestAnsiColours(TestCase):
    def test_ansi_colours_type(self):
        colours = ansi_colours()
        self.assertIsInstance(colours, dict)

    def test_ansi_colours_keys(self):
        colours = ansi_colours()

        expected_keys = {
            "red",
            "bright_red",
            "green",
            "bright_green",
            "yellow",
            "bright_yellow",
            "blue",
            "magenta",
            "bright_magenta",
            "cyan",
            "bright_cyan",
            "white",
            "bright_white",
            "end",
        }
        actual_keys = set(colours.keys())

        self.assertEqual(expected_keys, actual_keys)

    def test_ansi_colours_values_are_strings(self):
        colours = ansi_colours()

        for key, value in colours.items():
            self.assertIsInstance(
                value, str, f"Value for key '{key}' should be a string"
            )

    def test_ansi_colours_values_not_empty(self):
        colours = ansi_colours()

        for key, value in colours.items():
            self.assertTrue(
                len(value) > 0, f"Value for key '{key}' should not be empty"
            )

    def test_ansi_colours_red_value(self):
        colours = ansi_colours()

        expected_red = "\x1b[1;31m"
        actual_red = colours["red"]

        self.assertEqual(expected_red, actual_red)

    def test_ansi_colours_bright_red_value(self):
        colours = ansi_colours()

        expected_bright_red = "\x1b[91m"
        actual_bright_red = colours["bright_red"]

        self.assertEqual(expected_bright_red, actual_bright_red)

    def test_ansi_colours_end_value(self):
        colours = ansi_colours()

        expected_end = "\x1b[0m"
        actual_end = colours["end"]

        self.assertEqual(expected_end, actual_end)

    def test_ansi_colours_count(self):
        colours = ansi_colours()

        expected_count = 14
        actual_count = len(colours)

        self.assertEqual(expected_count, actual_count)
