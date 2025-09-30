import pytest
from unittest.mock import patch

from src.game import GameEngine
from src.exceptions import NoAttemptsLeftError
from src.word_checker import WordChecker


@pytest.fixture
def game_engine():
    return GameEngine()


def test_game_engine_init(game) -> None:
    """Check the initial parameters of the GameEngine class."""
    assert game.word_len == 5
    assert game.max_attempts == 6
    assert game.attempts == 6
    assert not hasattr(game, "word")


def test_generate_word(game) -> None:
    """Check that generate_word sets the word and WordChecker."""
    with patch("src.game.choice", return_value="книга"):
        game.generate_word()
        assert game.word == "книга"
        assert isinstance(game.wc, WordChecker)
        assert game.wc.correct_word == "книга"


def test_guess_valid_word(game) -> None:
    """Check the function guess with a valid word."""
    with patch("src.game.choice", return_value="книга"):
        game.generate_word()
        result = game.guess("гонка")
        assert game.attempts == 5
        assert result == "+г+ * +н+ +к+ а "


def test_guess_no_attempts_left(game) -> None:
    """Check that NoAttemptsLeftError is raised when no attempts are left."""
    game.attempts = 0
    with pytest.raises(NoAttemptsLeftError):
        game.guess("книга")


def test_guess_calls_word_checker(game) -> None:
    """Check that guess calls WordChecker methods."""
    with patch("src.game.choice", return_value="книга"):
        game.generate_word()
        with patch.object(
            game.wc, "assert_format_validation"
        ) as mock_validate, patch.object(
            game.wc, "check_guess", return_value="* * * * *"
        ) as mock_check:
            game.guess("гонка")
            mock_validate.assert_called_once_with("гонка")
            mock_check.assert_called_once_with("гонка")
