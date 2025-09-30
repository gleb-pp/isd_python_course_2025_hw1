import pytest
from unittest.mock import patch

from src.game_engine import GameEngine
from src.exceptions import NoAttemptsLeftError
from src.word_checker import WordChecker


@pytest.fixture
def game_engine():
    return GameEngine()


def test_game_engine_init(game_engine) -> None:
    """Check the initial parameters of the GameEngine class."""
    assert game_engine.word_len == 5
    assert game_engine.max_attempts == 6
    assert game_engine.attempts == 6
    assert not hasattr(game_engine, "word")


def test_generate_word(game_engine) -> None:
    """Check that generate_word sets the word and WordChecker."""
    with patch("src.game_engine.choice", return_value="книга"):
        game_engine.generate_word()
        assert game_engine.word == "книга"
        assert isinstance(game_engine.wc, WordChecker)
        assert game_engine.wc.correct_word == "книга"


def test_guess_valid_word(game_engine) -> None:
    """Check the function guess with a valid word."""
    with patch("src.game_engine.choice", return_value="книга"):
        game_engine.generate_word()
        resulted_mask = game_engine.guess("гонка")
        assert game_engine.attempts == 5
        assert resulted_mask == "+г+ * +н+ +к+ а "


def test_guess_no_attempts_left(game_engine) -> None:
    """Check that NoAttemptsLeftError is raised when no attempts are left."""
    game_engine.attempts = 0
    with pytest.raises(NoAttemptsLeftError):
        game_engine.guess("книга")


def test_guess_calls_word_checker(game_engine) -> None:
    """Check that guess calls WordChecker methods."""
    with patch("src.game_engine.choice", return_value="книга"):
        game_engine.generate_word()
        with patch.object(
            game_engine.wc, "assert_format_validation"
        ) as mock_validate, patch.object(
            game_engine.wc, "check_guess", return_value="* * * * *"
        ) as mock_check:
            game_engine.guess("гонка")
            mock_validate.assert_called_once_with("гонка")
            mock_check.assert_called_once_with("гонка")
