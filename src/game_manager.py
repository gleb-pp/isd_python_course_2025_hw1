from src.exceptions import (
    FormatError,
    NoAttemptsLeftError,
    UnknownWordError,
    WordLengthError,
)
from src.game import Game


class GameManager:
    """Class for managing the game flow."""

    def __init__(self, word_len: int = 5, max_attempts: int = 6) -> None:
        self.game = Game(word_len, max_attempts)

    def play(self) -> None:
        """Start the game loop."""
        self.game.generate_word()
        print(
            f"Добро пожаловать в InnoWordle! У вас есть {self.game.max_attempts} "
            f"попыток, чтобы отдагать слово длиной в {self.game.word_len} букв."
        )
        while True:
            guess = input(f"Введите слово (осталось попыток: {self.game.attempts}): ")
            try:
                result = self.game.guess(guess)
                print(result)
                if guess.strip().lower() == self.game.word:
                    print("Вы угадали слово!")
                    return
            except (WordLengthError, FormatError, UnknownWordError) as e:
                print(str(e))
            except NoAttemptsLeftError:
                print(f"Вы не угадали слово '{self.game.word}'")
                return
