from random import choice

from src.exceptions import NoAttemptsLeftError
from src.word_checker import WordChecker
from src.words import WORDS


class GameEngine:
    """Class for managing the game logic and state."""

    def __init__(self, word_len: int | None = 5, max_attempts: int | None = 6) -> None:
        self.word_len = word_len
        self.max_attempts = max_attempts
        self.attempts = max_attempts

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
