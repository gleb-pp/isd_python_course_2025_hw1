from random import choice

from src.exceptions import NoAttemptsLeftError
from src.word_checker import WordChecker
from src.words import WORDS


class Game:
    def __init__(self, word_len: int = 5, max_attempts: int = 6) -> None:
        self.word_len = word_len
        self.max_attempts = max_attempts
        self.attempts = max_attempts

    def generate_word(self) -> None:
        words = [word for word in WORDS if len(word) == self.word_len]
        self.word = choice(words)
        self.wc = WordChecker(self.word, words, self.word_len)

    def guess(self, guess: str) -> str:
        if self.attempts <= 0:
            raise NoAttemptsLeftError
        self.wc.assert_format_validation(guess)
        result = self.wc.check_guess(guess)
        self.attempts -= 1
        return result
