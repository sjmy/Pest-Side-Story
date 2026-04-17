from unittest import TestCase
from unittest.mock import patch
from game import answer_insect_trivia


class TestAnswerInsectTrivia(TestCase):
    @patch("game.get_user_choice")
    @patch("game.ansi_colours")
    def test_correct_answer_returns_true(
            self,
            mock_ansi_colours,
            mock_get_choice,
    ):
        """
        Test that correct answer returns True.
        """
        mock_ansi_colours.return_value = {
            "bright_green": "",
            "end": "",
            "blue": "",
        }
        mock_get_choice.return_value = "Nichelle Nichols"
        character = {
            "Name": "Monty",
            "XP": 0,
        }
        insect = {"Name": "Ladybug", "Attack": 2}
        trivia_question = {
            "Question": '"In Star Trek: The Original Series, who played the character Lieutenant Uhura?"',
            "Answer": "Nichelle Nichols",
        }
        answer_menu = {
            1: "Grace Jones",
            2: "Michelle Michaels",
            3: "Nichelle Nichols",
        }

        result = answer_insect_trivia(character, insect, trivia_question, answer_menu)

        self.assertTrue(result)

    @patch("game.get_user_choice")
    @patch("game.ansi_colours")
    def test_incorrect_answer_returns_false(
            self,
            mock_ansi_colours,
            mock_get_choice,
    ):
        """
        Test that incorrect answer returns False.
        """
        mock_ansi_colours.return_value = {
            "bright_green": "",
            "end": "",
            "blue": "",
        }
        mock_get_choice.return_value = "Grace Jones"
        character = {
            "Name": "Monty",
            "XP": 0,
        }
        insect = {"Name": "Hoverfly"}
        trivia_question = {
            "Question": '"In Star Trek: The Original Series, who played the character Lieutenant Uhura?"',
            "Answer": "Nichelle Nichols",
        }
        answer_menu = {
            1: "Grace Jones",
            2: "Michelle Michaels",
            3: "Nichelle Nichols",
        }

        result = answer_insect_trivia(character, insect, trivia_question, answer_menu)

        self.assertFalse(result)

    @patch("game.collect_xp")
    @patch("game.get_user_choice")
    @patch("game.ansi_colours")
    def test_correct_answer_calls_collect_xp(
            self,
            mock_ansi_colours,
            mock_get_choice,
            mock_collect_xp,
    ):
        """
        Test that collect_xp is called when answer is correct.
        """
        mock_ansi_colours.return_value = {
            "bright_green": "",
            "end": "",
            "blue": "",
        }
        mock_get_choice.return_value = "Zanzibar"
        character = {
            "Name": "Monty",
            "XP": 0,
        }
        insect = {"Name": "Dragonfly", "Attack": 5}
        trivia_question = {
            "Question": '"Freddie Mercury was born in what now-defunct African country?"',
            "Answer": "Zanzibar",
        }
        answer_menu = {
            1: "Zanzibar",
            2: "Zaire",
            3: "Rhodesia",
        }

        answer_insect_trivia(character, insect, trivia_question, answer_menu)

        mock_collect_xp.assert_called_once_with(character, insect)

    @patch("game.collect_xp")
    @patch("game.get_user_choice")
    @patch("game.ansi_colours")
    def test_incorrect_answer_does_not_call_collect_xp(
            self,
            mock_ansi_colours,
            mock_get_choice,
            mock_collect_xp,
    ):
        """
        Test that collect_xp is not called when answer is incorrect.
        """
        mock_ansi_colours.return_value = {
            "bright_green": "",
            "end": "",
            "blue": "",
        }
        mock_get_choice.return_value = "Zaire"
        character = {
            "Name": "Monty",
            "XP": 0,
        }
        insect = {"Name": "Ladybug"}
        trivia_question = {
            "Question": '"Freddie Mercury was born in what now-defunct African country?"',
            "Answer": "Zanzibar",
        }
        answer_menu = {
            1: "Zanzibar",
            2: "Zaire",
            3: "Rhodesia",
        }

        answer_insect_trivia(character, insect, trivia_question, answer_menu)

        mock_collect_xp.assert_not_called()

    @patch("game.get_user_choice")
    @patch("game.insect_encounter_text")
    @patch("game.ansi_colours")
    def test_insect_encounter_text_is_called(
            self,
            mock_ansi_colours,
            mock_insect_encounter,
            mock_get_choice,
    ):
        """
        Test that insect_encounter_text is called during trivia.
        """
        mock_ansi_colours.return_value = {
            "bright_green": "",
            "end": "",
            "blue": "",
        }
        mock_get_choice.return_value = "Tennessee"
        character = {"Name": "Sam", "XP": 0}
        insect = {"Name": "Lacewing", "Attack": 4}
        trivia_question = {
            "Question": '"What state was Dolly Parton born in?"',
            "Answer": "Tennessee",
        }
        answer_menu = {
            1: "Alabama",
            2: "Kentucky",
            3: "Tennessee",
        }

        answer_insect_trivia(character, insect, trivia_question, answer_menu)

        mock_insect_encounter.assert_called_once_with(character)

    @patch("game.get_user_choice")
    @patch("game.print_trivia_menu")
    @patch("game.ansi_colours")
    def test_print_trivia_menu_is_called(
            self,
            mock_ansi_colours,
            mock_print_trivia,
            mock_get_choice,
    ):
        """
        Test that print_trivia_menu is called during trivia.
        """
        mock_ansi_colours.return_value = {
            "blue": "",
            "bright_green": "",
            "end": "",
        }
        mock_get_choice.return_value = "53"
        character = {"Name": "Python"}
        insect = {"Name": "Ladybug"}
        trivia_question = {
            "Question": '"How old was Cher when she released her 1998 hit Believe?"',
            "Answer": "52",
        }
        answer_menu = {
            1: "60",
            2: "56",
            3: "52",
        }

        answer_insect_trivia(character, insect, trivia_question, answer_menu)

        mock_print_trivia.assert_called_once_with(trivia_question, answer_menu)

    @patch("game.get_user_choice")
    @patch("game.ansi_colours")
    def test_get_user_choice_is_called(
            self,
            mock_ansi_colours,
            mock_get_choice,
    ):
        """
        Test that get_user_choice is called during trivia.
        """
        mock_ansi_colours.return_value = {
            "bright_green": "",
            "end": "",
            "blue": "",
        }
        mock_get_choice.return_value = "52"
        character = {"Name": "Monty", "XP": 0}
        insect = {"Name": "Ladybug", "Attack": 2}
        trivia_question = {
            "Question": '"How old was Cher when she released her 1998 hit Believe?"',
            "Answer": "52",
        }
        answer_menu = {
            1: "60",
            2: "56",
            3: "52",
        }

        answer_insect_trivia(character, insect, trivia_question, answer_menu)

        mock_get_choice.assert_called_once_with(answer_menu)

    @patch("game.ansi_colours")
    def test_missing_insect_name_raises_value_error(
            self,
            mock_ansi_colours,
    ):
        """
        Test that ValueError is raised when insect is missing 'Name' key.
        """
        mock_ansi_colours.return_value = {
            "bright_green": "",
            "end": "",
            "blue": "",
        }
        character = {"Name": "Monty"}
        insect = {"Attack": 2}  # Missing 'Name' key
        trivia_question = {
            "Question": '"What is the answer?"',
            "Answer": "Correct",
        }
        answer_menu = {1: "Correct", 2: "Wrong"}

        with self.assertRaises(ValueError):
            answer_insect_trivia(character, insect, trivia_question, answer_menu)

    @patch("builtins.print")
    @patch("game.get_user_choice")
    @patch("game.ansi_colours")
    def test_correct_answer_prints_correct_message(
            self,
            mock_ansi_colours,
            mock_get_choice,
            mock_print,
    ):
        """
        Test that 'Correct!' message is printed for correct answer.
        """
        mock_ansi_colours.return_value = {
            "bright_green": "",
            "end": "",
            "blue": "",
        }
        mock_get_choice.return_value = "Correct"
        character = {"Name": "Monty", "XP": 0}
        insect = {"Name": "Ladybug", "Attack": 2}
        trivia_question = {
            "Question": '"What is the answer?"',
            "Answer": "Correct",
        }
        answer_menu = {1: "Correct", 2: "Wrong"}

        answer_insect_trivia(character, insect, trivia_question, answer_menu)

        # Check that "Correct!" was printed
        calls_list = [call[0][0] for call in mock_print.call_args_list]
        self.assertIn('"Correct!"', calls_list)

    @patch("builtins.print")
    @patch("game.get_user_choice")
    @patch("game.ansi_colours")
    def test_incorrect_answer_prints_wrong_message(
            self,
            mock_ansi_colours,
            mock_get_choice,
            mock_print,
    ):
        """
        Test that 'Wrong.' message is printed for incorrect answer.
        """
        mock_ansi_colours.return_value = {
            "bright_green": "",
            "end": "",
            "blue": "",
        }
        mock_get_choice.return_value = "Wrong"
        character = {"Name": "Monty"}
        insect = {"Name": "Dragonfly"}
        trivia_question = {
            "Question": '"What is the answer?"',
            "Answer": "Correct",
        }
        answer_menu = {1: "Correct", 2: "Wrong"}

        answer_insect_trivia(character, insect, trivia_question, answer_menu)

        # Check that "Wrong." was printed
        calls_list = [call[0][0] for call in mock_print.call_args_list]
        self.assertIn('"Wrong."', calls_list)
