from unittest import TestCase
from io import StringIO
from unittest.mock import patch
from text import print_trivia_menu


class TestPrintTriviaMenu(TestCase):
    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_contains_question(self, mock_output):
        """Test that the trivia question is printed."""
        trivia_question = {"Question": "What is the capital of France?"}
        answer_menu = {1: "Paris", 2: "London", 3: "Berlin"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("What is the capital of France?", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_contains_first_answer(self, mock_output):
        """Test that the first answer option is printed."""
        trivia_question = {"Question": "What is the capital of France?"}
        answer_menu = {1: "Paris", 2: "London", 3: "Berlin"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("Paris", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_contains_second_answer(self, mock_output):
        """Test that the second answer option is printed."""
        trivia_question = {"Question": "What is the capital of France?"}
        answer_menu = {1: "Paris", 2: "London", 3: "Berlin"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("London", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_contains_third_answer(self, mock_output):
        """Test that the third answer option is printed."""
        trivia_question = {"Question": "What is the capital of France?"}
        answer_menu = {1: "Paris", 2: "London", 3: "Berlin"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("Berlin", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_contains_all_numbers(self, mock_output):
        """Test that all menu numbers are printed."""
        trivia_question = {"Question": "What is the capital of France?"}
        answer_menu = {1: "Paris", 2: "London", 3: "Berlin"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("1.", output)
        self.assertIn("2.", output)
        self.assertIn("3.", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_contains_tabs(self, mock_output):
        """Test that tabs are used for formatting."""
        trivia_question = {"Question": "What is the capital of France?"}
        answer_menu = {1: "Paris", 2: "London", 3: "Berlin"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("\t", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_single_answer_option(self, mock_output):
        """Test printing a menu with a single answer option."""
        trivia_question = {"Question": "Is the sky blue?"}
        answer_menu = {1: "Yes"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("Is the sky blue?", output)
        self.assertIn("Yes", output)
        self.assertIn("1.", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_answer_one_formatted(self, mock_output):
        """Test that answer 1 is properly formatted."""
        trivia_question = {"Question": "What is the capital of France?"}
        answer_menu = {1: "Paris", 2: "London", 3: "Berlin"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("\t1. Paris", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_answer_two_formatted(self, mock_output):
        """Test that answer 2 is properly formatted."""
        trivia_question = {"Question": "What is the capital of France?"}
        answer_menu = {1: "Paris", 2: "London", 3: "Berlin"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("\t2. London", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_answer_three_formatted(self, mock_output):
        """Test that answer 3 is properly formatted."""
        trivia_question = {"Question": "What is the capital of France?"}
        answer_menu = {1: "Paris", 2: "London", 3: "Berlin"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("\t3. Berlin", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_question_at_start(self, mock_output):
        """Test that the question appears before the answer options."""
        trivia_question = {"Question": "What is the capital of France?"}
        answer_menu = {1: "Paris", 2: "London", 3: "Berlin"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        question_index = output.find("What is the capital of France?")
        answer_index = output.find("Paris")
        self.assertLess(question_index, answer_index)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_long_question(self, mock_output):
        """Test printing with a long question string."""
        trivia_question = {
            "Question": "In Star Trek: The Original Series, who played the character Lieutenant Uhura?"
        }
        answer_menu = {1: "Grace Jones", 2: "Michelle Michaels", 3: "Nichelle Nichols"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("Star Trek", output)
        self.assertIn("Uhura", output)
        self.assertIn("Nichelle Nichols", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_all_options_formatted(self, mock_output):
        """Test the complete formatting of all options."""
        trivia_question = {"Question": "What is the capital of France?"}
        answer_menu = {1: "Paris", 2: "London", 3: "Berlin"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("\t1. Paris", output)
        self.assertIn("\t2. London", output)
        self.assertIn("\t3. Berlin", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_question_with_special_characters(self, mock_output):
        """Test printing a question with special characters."""
        trivia_question = {"Question": "What's the answer? Really?"}
        answer_menu = {1: "Yes!", 2: "No!", 3: "Maybe?"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("What's the answer?", output)
        self.assertIn("Yes!", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_four_answer_options(self, mock_output):
        """Test printing a menu with four answer options."""
        trivia_question = {"Question": "Which is the largest planet?"}
        answer_menu = {1: "Saturn", 2: "Jupiter", 3: "Neptune", 4: "Uranus"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("Which is the largest planet?", output)
        self.assertIn("\t1. Saturn", output)
        self.assertIn("\t2. Jupiter", output)
        self.assertIn("\t3. Neptune", output)
        self.assertIn("\t4. Uranus", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_contains_newlines(self, mock_output):
        """Test that newlines are included in the output."""
        trivia_question = {"Question": "What is the capital of France?"}
        answer_menu = {1: "Paris"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        # Should contain newlines around the question
        self.assertIn("\n", output)

    @patch("sys.stdout", new_callable=StringIO)
    def test_print_trivia_menu_practical_scenario(self, mock_output):
        """Test a practical scenario with actual trivia data."""
        trivia_question = {
            "Question": "\"In Monty Python and the Holy Grail, what gift do the Knights Who Say 'Ni!' request?\""
        }
        answer_menu = {1: "A shrubbery", 2: "A European swallow", 3: "A newt"}
        print_trivia_menu(trivia_question, answer_menu)
        output = mock_output.getvalue()
        self.assertIn("Monty Python", output)
        self.assertIn("Holy Grail", output)
        self.assertIn("A shrubbery", output)
        self.assertIn("A European swallow", output)
        self.assertIn("A newt", output)
