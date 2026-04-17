from unittest import TestCase
from unittest.mock import patch
from creatures_and_items import make_ant_queen


class TestMakeAntQueen(TestCase):
    def test_make_ant_queen_type(self):
        rows, columns = 10, 10
        queen = make_ant_queen(rows, columns)
        self.assertIsInstance(queen, dict)

    def test_make_ant_queen_keys(self):
        rows, columns = 10, 10
        queen = make_ant_queen(rows, columns)

        self.assertIn("Name", queen)
        self.assertIn("HP", queen)
        self.assertIn("Max HP", queen)
        self.assertIn("Attack", queen)
        self.assertIn("X-coordinate", queen)
        self.assertIn("Y-coordinate", queen)

    def test_make_ant_queen_name(self):
        rows, columns = 10, 10
        queen = make_ant_queen(rows, columns)

        expected_name = "Ant Queen"
        actual_name = queen["Name"]
        self.assertEqual(expected_name, actual_name)

    def test_make_ant_queen_hp(self):
        rows, columns = 10, 10
        queen = make_ant_queen(rows, columns)

        expected_hp = 25
        actual_hp = queen["HP"]
        self.assertEqual(expected_hp, actual_hp)

    def test_make_ant_queen_max_hp(self):
        rows, columns = 10, 10
        queen = make_ant_queen(rows, columns)

        expected_max_hp = 25
        actual_max_hp = queen["Max HP"]
        self.assertEqual(expected_max_hp, actual_max_hp)

    def test_make_ant_queen_attack(self):
        rows, columns = 10, 10
        queen = make_ant_queen(rows, columns)

        expected_attack = 10
        actual_attack = queen["Attack"]
        self.assertEqual(expected_attack, actual_attack)

    @patch("creatures_and_items.random.randint", return_value=0)
    def test_make_ant_queen_x_coordinate(self, _):
        rows, columns = 10, 10
        queen = make_ant_queen(rows, columns)

        expected_x = 9
        actual_x = queen["X-coordinate"]
        self.assertEqual(expected_x, actual_x)

    @patch("creatures_and_items.random.randint", return_value=5)
    def test_make_ant_queen_y_coordinate_middle(self, _):
        rows, columns = 10, 10
        queen = make_ant_queen(rows, columns)

        expected_y = 5
        actual_y = queen["Y-coordinate"]
        self.assertEqual(expected_y, actual_y)

    @patch("creatures_and_items.random.randint", return_value=0)
    def test_make_ant_queen_y_coordinate_first_column(self, _):
        rows, columns = 10, 10
        queen = make_ant_queen(rows, columns)

        expected_y = 0
        actual_y = queen["Y-coordinate"]
        self.assertEqual(expected_y, actual_y)

    @patch("creatures_and_items.random.randint", return_value=9)
    def test_make_ant_queen_y_coordinate_last_column(self, _):
        rows, columns = 10, 10
        queen = make_ant_queen(rows, columns)

        expected_y = 9
        actual_y = queen["Y-coordinate"]
        self.assertEqual(expected_y, actual_y)

    @patch("creatures_and_items.random.randint", return_value=0)
    def test_make_ant_queen_small_board_x_coordinate(self, _):
        rows, columns = 5, 5
        queen = make_ant_queen(rows, columns)

        expected_x = 4
        actual_x = queen["X-coordinate"]
        self.assertEqual(expected_x, actual_x)

    @patch("creatures_and_items.random.randint", return_value=2)
    def test_make_ant_queen_small_board_y_coordinate(self, _):
        rows, columns = 5, 5
        queen = make_ant_queen(rows, columns)

        expected_y = 2
        actual_y = queen["Y-coordinate"]
        self.assertEqual(expected_y, actual_y)

    @patch("creatures_and_items.random.randint", return_value=15)
    def test_make_ant_queen_large_board_x_coordinate(self, _):
        rows, columns = 20, 20
        queen = make_ant_queen(rows, columns)

        expected_x = 19
        actual_x = queen["X-coordinate"]
        self.assertEqual(expected_x, actual_x)

    @patch("creatures_and_items.random.randint", return_value=15)
    def test_make_ant_queen_large_board_y_coordinate(self, _):
        rows, columns = 20, 20
        queen = make_ant_queen(rows, columns)

        expected_y = 15
        actual_y = queen["Y-coordinate"]
        self.assertEqual(expected_y, actual_y)
