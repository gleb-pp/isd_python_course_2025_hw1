from re import match

from src.exceptions import FormatError, UnknownWordError, WordLengthError


class WordChecker:
    """Class for checking the guessed words."""

    DEFAULT_WORD_LEN = 5

    def __init__(
        self,
        correct_word: str,
        word_list: list[str],
        word_len: int | None = DEFAULT_WORD_LEN,
        regex: str | None = r"^[а-яё]+$",
    ) -> None:
        self.correct_word = correct_word.strip().lower()
        self.word_list = word_list
        self.word_len: int = word_len if word_len is not None else self.DEFAULT_WORD_LEN
        self.regex = regex if regex is not None else r"^[а-яё]+$"

    def assert_format_validation(self, word: str) -> None:
        """Check if the word in in the correct format."""
        word = word.strip().lower()
        if len(word) != self.word_len:
            raise WordLengthError(self.word_len)
        if not match(self.regex, word):
            raise FormatError
        if word not in self.word_list:
            raise UnknownWordError

    def check_guess(self, guess: str) -> str:
        """Check the guessed word against the correct word.

        Returns a string with the masked result.
        """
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
