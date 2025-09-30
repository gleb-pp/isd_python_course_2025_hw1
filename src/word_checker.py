from re import match

from src.exceptions import FormatError, UnknownWordError, WordLengthError


class WordChecker:
    def __init__(self,
                 correct_word : str,
                 word_list : list[str],
                 word_len : int = 5) -> None:
        self.correct_word = correct_word.strip().lower()
        self.word_list = word_list
        self.word_len = word_len

    def assert_format_validation(self, word: str) -> None:
        word = word.strip().lower()
        if len(word) != self.word_len:
            raise WordLengthError(self.word_len)
        if not match(r"^[а-яё]+$", word):
            raise FormatError
        if word not in self.word_list:
            raise UnknownWordError

    def check_guess(self, guess: str) -> str:

        res = ""
        guess = guess.strip().lower()
        for i in range(self.word_len):
            if guess[i] == self.correct_word[i]:
                res += guess[i] + " "
            elif guess[i] in self.correct_word:
                res += "+" + guess[i] + "+ "
            else:
                res += "* "
        return res
