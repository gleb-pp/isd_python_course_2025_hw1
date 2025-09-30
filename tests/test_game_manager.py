from unittest.mock import patch

import pytest

from src.game_manager import GameManager


class TestGameManager:
    """Tests for the GameManager class."""

    @pytest.fixture(autouse=True)
    def setup_game_manager(self) -> None:
        """Fixture for creating a GameManager instance."""
        self.game_manager = GameManager()

    def test_game_manager_init(self) -> None:
        """Check the initialization of GameManager."""
        assert (
            self.game_manager.game_engine.word_len
            == self.game_manager.game_engine.DEFAULT_WORD_LEN
        )
        assert (
            self.game_manager.game_engine.max_attempts
            == self.game_manager.game_engine.DEFAULT_MAX_ATTEMPTS
        )

    def test_play_win(self) -> None:
        """Check the winning scenario."""
        with patch("builtins.input", side_effect=["книга"]), patch(
            "builtins.print"
        ) as mock_print, patch("src.game_engine.choice", return_value="книга"):
            self.game_manager.game_engine.generate_word()
            self.game_manager.play()
            mock_print.assert_any_call("Вы угадали слово!")

    def test_play_lose(self) -> None:
        """Check the losing scenario."""
        with patch("builtins.input", side_effect=["киоск"] * 7), patch(
            "builtins.print"
        ) as mock_print, patch("src.game_engine.choice", return_value="книга"):
            self.game_manager.game_engine.generate_word()
            self.game_manager.play()
            mock_print.assert_any_call("Вы не угадали слово 'книга'")

    def test_play_invalid_input(self) -> None:
        """Check the handling of invalid inputs."""
        with patch(
            "builtins.input", side_effect=["кит", "kiosk", "ппппп", "книга"]
        ), patch("builtins.print") as mock_print, patch(
            "src.game_engine.choice", return_value="книга"
        ):
            self.game_manager.game_engine.generate_word()
            self.game_manager.play()
            mock_print.assert_any_call("Слово должно состоять ровно из 5 букв")
            mock_print.assert_any_call("Слово должно состоять только из русских букв")
            mock_print.assert_any_call("Слова нет в списке допустимых слов")
            mock_print.assert_any_call("Вы угадали слово!")
