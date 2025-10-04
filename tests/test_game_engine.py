from unittest.mock import patch

import pytest

from src.exceptions import GameFinishedError
from src.game.engine import GameEngine
from src.game.guess import Guess
from src.game.status import GameStatus
from src.word_checker import WordChecker


class TestGameEngine:
    """Tests for the GameEngine class."""

    @pytest.fixture(autouse=True)
    def setup_game_engine(self) -> None:
        """Fixture for creating a GameEngine instance."""
        with patch("src.game.engine.choice", return_value="книга"):
            self.game_engine = GameEngine()

    def test__game_engine_init(self) -> None:
        """Check the initial parameters of the GameEngine class."""
        assert self.game_engine.word_len == self.game_engine.DEFAULT_WORD_LEN
        assert self.game_engine.max_attempts == self.game_engine.DEFAULT_MAX_ATTEMPTS
        assert self.game_engine.word == "книга"
        assert isinstance(self.game_engine.word_checker, WordChecker)
        assert self.game_engine.word_checker.correct_word == "книга"

    def test__guess_valid_word(self) -> None:
        """Check the function guess with a valid word."""
        guess_result = self.game_engine.guess(
            Guess("гонка", GameStatus.ONGOING, self.game_engine.DEFAULT_MAX_ATTEMPTS)
        )
        assert guess_result.mask == "+г+ * +н+ +к+ а "
        assert guess_result.attempts_left == self.game_engine.DEFAULT_MAX_ATTEMPTS - 1

    def test__guess_no_attempts_left(self) -> None:
        """Check that GameFinishedError is raised when no attempts are left."""
        with pytest.raises(GameFinishedError):
            self.game_engine.guess(Guess("гонка", GameStatus.LOSE, 0))

    def test__guess_calls_word_checker(self) -> None:
        """Check that guess calls WordChecker methods."""
        with patch.object(
            self.game_engine.word_checker, "assert_format_validation"
        ) as mock_validate, patch.object(
            self.game_engine.word_checker, "check_guess", return_value="* * * * *"
        ) as mock_check:
            self.game_engine.guess(
                Guess(
                    "гонка", GameStatus.ONGOING, self.game_engine.DEFAULT_MAX_ATTEMPTS
                )
            )
            mock_validate.assert_called_once_with("гонка")
            mock_check.assert_called_once_with("гонка")
