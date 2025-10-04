from enum import Enum
from random import choice

from src.exceptions import GameFinishedError
from src.word_checker import WordChecker
from src.words import WORDS


class GameEngine:
    """Class for managing the game logic and state."""

    DEFAULT_WORD_LEN = 5
    DEFAULT_MAX_ATTEMPTS = 6

    class GameStatus(Enum):
        """Game status enumeration."""

        WIN = "win"
        LOSE = "lose"
        ONGOING = "ongoing"

    def __init__(
        self,
        word_len: int | None = DEFAULT_WORD_LEN,
        max_attempts: int | None = DEFAULT_MAX_ATTEMPTS,
    ) -> None:
        self.word_len = self.DEFAULT_WORD_LEN if word_len is None else word_len
        self.max_attempts = (
            self.DEFAULT_MAX_ATTEMPTS if max_attempts is None else max_attempts
        )
        self.attempts = self.max_attempts
        self.game_status = self.GameStatus.ONGOING
        self._generate_word()

    def _generate_word(self) -> None:
        """Generate a random word from the word list."""
        words = [word for word in WORDS if len(word) == self.word_len]
        self.word = choice(words)
        self.word_checker = WordChecker(self.word, words, self.word_len)

    def guess(self, guess: str) -> str:
        """Process a guessed word and return the masked result."""
        # check if the game is already finished
        if self.game_status != self.GameStatus.ONGOING:
            raise GameFinishedError

        # validate and check the guess
        self.word_checker.assert_format_validation(guess)
        resulted_mask = self.word_checker.check_guess(guess)
        self.attempts -= 1

        # update game status
        if self.attempts <= 0:
            self.game_status = self.GameStatus.LOSE
        if guess.strip().lower() == self.word:
            self.game_status = self.GameStatus.WIN

        return resulted_mask
