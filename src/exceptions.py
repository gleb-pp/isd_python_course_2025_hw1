class WordLengthError(ValueError):
    """Exception raised when the word length is incorrect."""

    def __init__(self, word_len: int) -> None:
        super().__init__(f"Слово должно состоять ровно из {word_len} букв")


class FormatError(ValueError):
    """Exception raised when the word format (language) is incorrect."""

    def __init__(self) -> None:
        super().__init__("Слово должно состоять только из русских букв")


class UnknownWordError(ValueError):
    """Exception raised when the word is not in the allowed words list."""

    def __init__(self) -> None:
        super().__init__("Слова нет в списке допустимых слов")


class NoAttemptsLeftError(ValueError):
    """Exception raised when there are no attempts left."""

    def __init__(self) -> None:
        super().__init__("Попытки закончились.")
