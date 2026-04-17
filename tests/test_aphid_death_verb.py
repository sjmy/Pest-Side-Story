from unittest import TestCase
from unittest.mock import patch
from text import aphid_death_verb


class TestAphidDeathVerb(TestCase):
    @patch("text.random.choice")
    def test_aphid_death_verb_kills(self, mock_choice):
        """Test aphid_death_verb returns kills."""
        mock_choice.return_value = "kills"

        result = aphid_death_verb()

        self.assertEqual(result, "kills")

    @patch("text.random.choice")
    def test_aphid_death_verb_slays(self, mock_choice):
        """Test aphid_death_verb returns slays."""
        mock_choice.return_value = "slays"

        result = aphid_death_verb()

        self.assertEqual(result, "slays")

    @patch("text.random.choice")
    def test_aphid_death_verb_murders(self, mock_choice):
        """Test aphid_death_verb returns murders."""
        mock_choice.return_value = "murders"

        result = aphid_death_verb()

        self.assertEqual(result, "murders")

    @patch("text.random.choice")
    def test_aphid_death_verb_destroys(self, mock_choice):
        """Test aphid_death_verb returns destroys."""
        mock_choice.return_value = "destroys"

        result = aphid_death_verb()

        self.assertEqual(result, "destroys")

    @patch("text.random.choice")
    def test_aphid_death_verb_slaughters(self, mock_choice):
        """Test aphid_death_verb returns slaughters."""
        mock_choice.return_value = "slaughters"

        result = aphid_death_verb()

        self.assertEqual(result, "slaughters")

    @patch("text.random.choice")
    def test_aphid_death_verb_butchers(self, mock_choice):
        """Test aphid_death_verb returns butchers."""
        mock_choice.return_value = "butchers"

        result = aphid_death_verb()

        self.assertEqual(result, "butchers")

    @patch("text.random.choice")
    def test_aphid_death_verb_crushes(self, mock_choice):
        """Test aphid_death_verb returns crushes."""
        mock_choice.return_value = "crushes"

        result = aphid_death_verb()

        self.assertEqual(result, "crushes")

    @patch("text.random.choice")
    def test_aphid_death_verb_pulverizes(self, mock_choice):
        """Test aphid_death_verb returns pulverizes."""
        mock_choice.return_value = "pulverizes"

        result = aphid_death_verb()

        self.assertEqual(result, "pulverizes")

    @patch("text.random.choice")
    def test_aphid_death_verb_smashes(self, mock_choice):
        """Test aphid_death_verb returns smashes."""
        mock_choice.return_value = "smashes"

        result = aphid_death_verb()

        self.assertEqual(result, "smashes")

    @patch("text.random.choice")
    def test_aphid_death_verb_smushes(self, mock_choice):
        """Test aphid_death_verb returns smushes."""
        mock_choice.return_value = "smushes"

        result = aphid_death_verb()

        self.assertEqual(result, "smushes")

    @patch("text.random.choice")
    def test_aphid_death_verb_squishes(self, mock_choice):
        """Test aphid_death_verb returns squishes."""
        mock_choice.return_value = "squishes"

        result = aphid_death_verb()

        self.assertEqual(result, "squishes")

    @patch("text.random.choice")
    def test_aphid_death_verb_obliterates(self, mock_choice):
        """Test aphid_death_verb returns obliterates."""
        mock_choice.return_value = "obliterates"

        result = aphid_death_verb()

        self.assertEqual(result, "obliterates")

    @patch("text.random.choice")
    def test_aphid_death_verb_returns_string(self, mock_choice):
        """Test aphid_death_verb returns a string."""
        mock_choice.return_value = "kills"

        result = aphid_death_verb()

        self.assertIsInstance(result, str)

    @patch("text.random.choice")
    def test_aphid_death_verb_calls_random_choice(self, mock_choice):
        """Test aphid_death_verb calls random.choice."""
        mock_choice.return_value = "kills"

        aphid_death_verb()

        mock_choice.assert_called_once()
