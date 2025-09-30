from src.exceptions import (
    FormatError,
    NoAttemptsLeftError,
    UnknownWordError,
    WordLengthError,
)
from src.game_engine import GameEngine


class GameManager:
    """Class for managing the game flow."""

    def __init__(self,
                 word_len: int | None = 5,
                 max_attempts: int | None = 6) -> None:
        self.game_engine = GameEngine(word_len, max_attempts)

    def play(self) -> None:
        """Start the game loop."""
        self.game_engine.generate_word()
        print(
            f"Добро пожаловать в InnoWordle! У вас есть "
            f"{self.game_engine.max_attempts} попыток, чтобы отдагать "
            f"слово длиной в {self.game_engine.word_len} букв."
        )
        while self.game_engine.attempts > 0:
            guess = input(
                f"Введите слово (осталось попыток: {self.game_engine.attempts}): "
            )
            try:
                resulted_mask = self.game_engine.guess(guess)
                print(resulted_mask)
                if guess.strip().lower() == self.game_engine.word:
                    print("Вы угадали слово!")
                    return
            except (WordLengthError, FormatError, UnknownWordError) as e:
                print(str(e))
            except NoAttemptsLeftError:
                print(f"Вы не угадали слово '{self.game_engine.word}'")
                return
        print(f"Вы не угадали слово '{self.game_engine.word}'")
