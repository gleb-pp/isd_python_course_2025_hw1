from typing import List
import re


class WordChecker():
    def __init__(self, correct_word : str, word_list : List[str], word_len : int = 5):
        self.correct_word = correct_word.strip().lower()
        self.word_list = word_list
        self.word_len = word_len

    def assert_format_validation(self, word: str) -> None:
        word = word.strip().lower()
        if len(word) != self.word_len:
            raise ValueError(f"Word must be {self.word_len} letters long")
        if not re.match(r'^[а-яё]+$', word):
            raise ValueError("Word must contain only Russian letters")
        if word not in self.word_list:
            raise ValueError("No such word in the dictionary")
    
    def check_guess(self, guess) -> str:
        res = ''
        guess = guess.strip().lower()
        for i in range(self.word_len):
            if guess[i] == self.correct_word[i]:
                res += guess[i] + " "
            elif guess[i] in self.correct_word:
                res += "+" + guess[i] + "+ "
            else:
                res += '* '
        return res
