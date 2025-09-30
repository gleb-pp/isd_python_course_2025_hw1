from unittest.mock import patch

import pytest

from src.exceptions import NoAttemptsLeftError
from src.game_engine import GameEngine
from src.word_checker import WordChecker


class TestGameEngine:
    """Tests for the GameEngine class."""

    @pytest.fixture(autouse=True)
    def setup_game_engine(self) -> None:
        """Fixture for creating a GameEngine instance."""
        self.game_engine = GameEngine()

    def test_game_engine_init(self) -> None:
        """Check the initial parameters of the GameEngine class."""
        assert self.game_engine.word_len == self.game_engine.DEFAULT_WORD_LEN
        assert self.game_engine.max_attempts == self.game_engine.DEFAULT_MAX_ATTEMPTS
        assert self.game_engine.attempts == self.game_engine.DEFAULT_MAX_ATTEMPTS
        assert not hasattr(self.game_engine, "word")

    def test_generate_word(self) -> None:
        """Check that generate_word sets the word and WordChecker."""
        with patch("src.game_engine.choice", return_value="книга"):
            self.game_engine.generate_word()
            assert self.game_engine.word == "книга"
            assert isinstance(self.game_engine.wc, WordChecker)
            assert self.game_engine.wc.correct_word == "книга"

    def test_guess_valid_word(self) -> None:
        """Check the function guess with a valid word."""
        with patch("src.game_engine.choice", return_value="книга"):
            self.game_engine.generate_word()
            resulted_mask = self.game_engine.guess("гонка")
            assert (
                self.game_engine.attempts == self.game_engine.DEFAULT_MAX_ATTEMPTS - 1
            )
            assert resulted_mask == "+г+ * +н+ +к+ а "

    def test_guess_no_attempts_left(self) -> None:
        """Check that NoAttemptsLeftError is raised when no attempts are left."""
        self.game_engine.attempts = 0
        with pytest.raises(NoAttemptsLeftError):
            self.game_engine.guess("книга")

    def test_guess_calls_word_checker(self) -> None:
        """Check that guess calls WordChecker methods."""
        with patch("src.game_engine.choice", return_value="книга"):
            self.game_engine.generate_word()
            with patch.object(
                self.game_engine.wc, "assert_format_validation"
            ) as mock_validate, patch.object(
                self.game_engine.wc, "check_guess", return_value="* * * * *"
            ) as mock_check:
                self.game_engine.guess("гонка")
                mock_validate.assert_called_once_with("гонка")
                mock_check.assert_called_once_with("гонка")
