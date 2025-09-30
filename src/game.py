from random import choice
from src.word_checker import WordChecker


class Game():
    def __init__(self, word_len=5, max_attempts=6):
        self.word_len = word_len
        self.max_attempts = max_attempts
        self.attempts = max_attempts
    
    def generate_word(self) -> None:
        with open('src/words.txt') as f:
            words = [line.strip() for line in f if len(line.strip()) == self.word_len]
            self.word = choice(words)
            self.wc = WordChecker(self.word, words, self.word_len)

    def guess(self, guess) -> str:
        if self.attempts <= 0:
            raise ValueError("No attempts left")
        self.wc.assert_format_validation(guess)
        result = self.wc.check_guess(guess)
        self.attempts -= 1
        return result
