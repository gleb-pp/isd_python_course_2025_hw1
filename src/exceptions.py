class WordLengthError(ValueError):
    def __init__(self, word_len: int) -> None:
        super().__init__(f"Слово должно состоять ровно из {word_len} букв")

class FormatError(ValueError):
    def __init__(self) -> None:
        super().__init__("Слово должно состоять только из русских букв")

class UnknownWordError(ValueError):
    def __init__(self) -> None:
        super().__init__("Слова нет в списке допустимых слов")

class NoAttemptsLeftError(ValueError):
    def __init__(self) -> None:
        super().__init__("Попытки закончились.")
