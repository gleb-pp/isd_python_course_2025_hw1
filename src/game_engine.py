from random import choice

from src.exceptions import NoAttemptsLeftError
from src.word_checker import WordChecker
from src.words import WORDS


class GameEngine:
    """Class for managing the game logic and state."""

    DEFAULT_WORD_LEN = 5
    DEFAULT_MAX_ATTEMPTS = 6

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

    def generate_word(self) -> None:
        """Generate a random word from the word list."""
        words = [word for word in WORDS if len(word) == self.word_len]
        self.word = choice(words)
        self.wc = WordChecker(self.word, words, self.word_len)

    def guess(self, guess: str) -> str:
        """Process a guessed word and return the masked result."""
        if self.attempts <= 0:
            raise NoAttemptsLeftError
        self.wc.assert_format_validation(guess)
        resulted_mask = self.wc.check_guess(guess)
        self.attempts -= 1
        return resulted_mask
