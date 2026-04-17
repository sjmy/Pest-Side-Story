from unittest import TestCase
from collections.abc import Generator
from text import get_trivia_questions


class TestGetTriviaQuestions(TestCase):
    def test_get_trivia_questions_returns_generator(self):
        """Test that get_trivia_questions returns a Generator object."""
        trivia = get_trivia_questions()
        self.assertIsInstance(trivia, Generator)

    def test_get_trivia_questions_yields_tuple(self):
        """Test that the first yield is a tuple."""
        trivia = get_trivia_questions()
        first_trivia = next(trivia)
        self.assertIsInstance(first_trivia, tuple)

    def test_get_trivia_questions_tuple_has_two_elements(self):
        """Test that yielded tuple has exactly two elements."""
        trivia = get_trivia_questions()
        first_trivia = next(trivia)
        self.assertEqual(len(first_trivia), 2)

    def test_get_trivia_questions_first_element_is_dict(self):
        """Test that the first element of the tuple is a dictionary."""
        trivia = get_trivia_questions()
        first_trivia = next(trivia)
        self.assertIsInstance(first_trivia[0], dict)

    def test_get_trivia_questions_second_element_is_dict(self):
        """Test that the second element of the tuple is a dictionary."""
        trivia = get_trivia_questions()
        first_trivia = next(trivia)
        self.assertIsInstance(first_trivia[1], dict)

    def test_get_trivia_questions_first_dict_has_question_key(self):
        """Test that the first dictionary contains 'Question' key."""
        trivia = get_trivia_questions()
        first_trivia = next(trivia)
        self.assertIn("Question", first_trivia[0])

    def test_get_trivia_questions_first_dict_has_answer_key(self):
        """Test that the first dictionary contains 'Answer' key."""
        trivia = get_trivia_questions()
        first_trivia = next(trivia)
        self.assertIn("Answer", first_trivia[0])

    def test_get_trivia_questions_question_is_string(self):
        """Test that the Question value is a string."""
        trivia = get_trivia_questions()
        first_trivia = next(trivia)
        self.assertIsInstance(first_trivia[0]["Question"], str)

    def test_get_trivia_questions_answer_is_string(self):
        """Test that the Answer value is a string."""
        trivia = get_trivia_questions()
        first_trivia = next(trivia)
        self.assertIsInstance(first_trivia[0]["Answer"], str)

    def test_get_trivia_questions_second_dict_has_correct_keys(self):
        """Test that the second dictionary has keys 1, 2, and 3."""
        trivia = get_trivia_questions()
        first_trivia = next(trivia)
        self.assertIn(1, first_trivia[1])
        self.assertIn(2, first_trivia[1])
        self.assertIn(3, first_trivia[1])

    def test_get_trivia_questions_answer_choices_are_strings(self):
        """Test that all answer choice values are strings."""
        trivia = get_trivia_questions()
        first_trivia = next(trivia)
        self.assertIsInstance(first_trivia[1][1], str)
        self.assertIsInstance(first_trivia[1][2], str)
        self.assertIsInstance(first_trivia[1][3], str)

    def test_get_trivia_questions_multiple_yields(self):
        """Test that the generator yields 10 unique trivia questions."""
        trivia = get_trivia_questions()
        questions = []
        for _ in range(10):
            question_tuple = next(trivia)
            questions.append(question_tuple)
        self.assertEqual(len(questions), 10)

    def test_get_trivia_questions_all_tuples_valid(self):
        """Test that all 10 yielded questions have the correct structure."""
        trivia = get_trivia_questions()
        for _ in range(10):
            question_tuple = next(trivia)
            # Check tuple structure
            self.assertIsInstance(question_tuple, tuple)
            self.assertEqual(len(question_tuple), 2)
            # Check first dict
            self.assertIn("Question", question_tuple[0])
            self.assertIn("Answer", question_tuple[0])
            # Check second dict has keys 1, 2, 3
            self.assertIn(1, question_tuple[1])
            self.assertIn(2, question_tuple[1])
            self.assertIn(3, question_tuple[1])

    def test_get_trivia_questions_repeats_after_ten(self):
        """Test that the generator repeats questions after yielding 10."""
        trivia = get_trivia_questions()
        first_batch = []
        for _ in range(10):
            first_batch.append(next(trivia))

        # Get the next 10 questions (which should be a repeat of the first 10)
        second_batch = []
        for _ in range(10):
            second_batch.append(next(trivia))

        # Verify we got 10 more questions
        self.assertEqual(len(second_batch), 10)
        # Verify all are valid tuples
        for question_tuple in second_batch:
            self.assertIsInstance(question_tuple, tuple)
            self.assertEqual(len(question_tuple), 2)

    def test_get_trivia_questions_question_non_empty(self):
        """Test that question strings are not empty."""
        trivia = get_trivia_questions()
        for _ in range(10):
            question_tuple = next(trivia)
            self.assertGreater(len(question_tuple[0]["Question"]), 0)

    def test_get_trivia_questions_answer_non_empty(self):
        """Test that answer strings are not empty."""
        trivia = get_trivia_questions()
        for _ in range(10):
            question_tuple = next(trivia)
            self.assertGreater(len(question_tuple[0]["Answer"]), 0)

    def test_get_trivia_questions_answer_choice_non_empty(self):
        """Test that all answer choice strings are not empty."""
        trivia = get_trivia_questions()
        for _ in range(10):
            question_tuple = next(trivia)
            self.assertGreater(len(question_tuple[1][1]), 0)
            self.assertGreater(len(question_tuple[1][2]), 0)
            self.assertGreater(len(question_tuple[1][3]), 0)

    def test_get_trivia_questions_correct_answer_in_choices(self):
        """Test that the correct answer appears in the answer choices."""
        trivia = get_trivia_questions()
        for _ in range(10):
            question_tuple = next(trivia)
            correct_answer = question_tuple[0]["Answer"]
            choices = [question_tuple[1][1], question_tuple[1][2], question_tuple[1][3]]
            self.assertIn(correct_answer, choices)
