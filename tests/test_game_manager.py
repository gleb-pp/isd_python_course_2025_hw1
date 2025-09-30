import pytest
from src.game_manager import GameManager
from unittest.mock import patch


@pytest.fixture
def game_manager():
    return GameManager()


def test_game_manager_init(game_manager) -> None:
    """Check the initialization of GameManager."""
    assert game_manager.game_engine.word_len == 5
    assert game_manager.game_engine.max_attempts == 6


def test_play_win(game_manager) -> None:
    """Check the winning scenario."""
    with patch("builtins.input", side_effect=["книга"]), patch(
        "builtins.print"
    ) as mock_print, patch("src.game_engine.choice", return_value="книга"):
        game_manager.game_engine.generate_word()
        game_manager.play()
        mock_print.assert_any_call("Вы угадали слово!")


def test_play_lose(game_manager) -> None:
    """Check the losing scenario."""
    with patch("builtins.input", side_effect=["киоск"] * 7), patch(
        "builtins.print"
    ) as mock_print, patch("src.game_engine.choice", return_value="книга"):
        game_manager.game_engine.generate_word()
        game_manager.play()
        mock_print.assert_any_call("Вы не угадали слово 'книга'")


def test_play_invalid_input(game_manager) -> None:
    """Check the handling of invalid inputs."""
    with patch("builtins.input", side_effect=["кит", "kiosk", "ппппп", "книга"]), patch(
        "builtins.print"
    ) as mock_print, patch("src.game_engine.choice", return_value="книга"):
        game_manager.game_engine.generate_word()
        game_manager.play()
        mock_print.assert_any_call("Слово должно состоять ровно из 5 букв")
        mock_print.assert_any_call("Слово должно состоять только из русских букв")
        mock_print.assert_any_call("Слова нет в списке допустимых слов")
        mock_print.assert_any_call("Вы угадали слово!")
