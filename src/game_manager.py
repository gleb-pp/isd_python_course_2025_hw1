from src.exceptions import (
    FormatError,
    GameFinishedError,
    UnknownWordError,
    WordLengthError,
)
from src.game_engine import GameEngine


class GameManager:
    """Class for managing the game flow."""

    def __init__(self, word_len: int | None = 5, max_attempts: int | None = 6) -> None:
        self.game_engine = GameEngine(word_len, max_attempts)

    def play(self) -> None:
        """Start the game loop."""
        print(
            f"Добро пожаловать в InnoWordle! У вас есть "
            f"{self.game_engine.max_attempts} попыток, чтобы отдагать "
            f"слово длиной в {self.game_engine.word_len} букв."
        )
        while True:
            guess = input(
                f"Введите слово (осталось попыток: {self.game_engine.attempts}): "
            )

            # process the guess
            try:
                resulted_mask = self.game_engine.guess(guess)
                print(resulted_mask)
            except (WordLengthError, FormatError, UnknownWordError) as e:
                print(str(e))
            except GameFinishedError:
                print(f"Игра завершена. Загаданное слово: '{self.game_engine.word}'")
                return

            # check game status
            match self.game_engine.game_status:
                case self.game_engine.GameStatus.LOSE:
                    print(f"Вы не угадали слово '{self.game_engine.word}'")
                    return
                case self.game_engine.GameStatus.WIN:
                    print("Вы угадали слово!")
                    return
