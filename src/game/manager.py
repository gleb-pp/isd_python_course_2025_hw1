from src.exceptions import (
    FormatError,
    GameFinishedError,
    UnknownWordError,
    WordLengthError,
)
from src.game.engine import GameEngine
from src.game.guess import Guess
from src.game.guess_result import GuessResult
from src.game.status import GameStatus


class GameManager:
    """Class for managing the game flow."""

    def __init__(self, word_len: int | None = 5, max_attempts: int | None = 6) -> None:
        self.game_engine = GameEngine(word_len, max_attempts)
        self.word_len = word_len if word_len is not None else 5
        self.max_attempts = max_attempts if max_attempts is not None else 6

    def play(self) -> None:
        """Start the game loop."""
        print(
            f"Добро пожаловать в InnoWordle! У вас есть "
            f"{self.max_attempts} попыток, чтобы отдагать "
            f"слово длиной в {self.word_len} букв."
        )

        # default guess result
        guess_result = GuessResult(
            "* " * self.word_len, GameStatus.ONGOING, self.max_attempts
        )

        # game loop
        while True:
            word_attempt = input(
                f"Введите слово (осталось попыток: {guess_result.attempts_left}): "
            )

            # process the guess
            try:
                guess_result = self.game_engine.guess(
                    Guess(
                        word_attempt,
                        guess_result.game_status,
                        guess_result.attempts_left,
                    )
                )
                print(guess_result.mask)
            except (WordLengthError, FormatError, UnknownWordError) as e:
                print(str(e))
            except GameFinishedError:
                print(f"Игра завершена. Загаданное слово: '{guess_result.answer}'")
                return

            # check game status
            match guess_result.game_status:
                case GameStatus.LOSE:
                    print(f"Вы не угадали слово '{guess_result.answer}'")
                    return
                case GameStatus.WIN:
                    print("Вы угадали слово!")
                    return
