import pytest

from src.exceptions import FormatError, UnknownWordError, WordLengthError
from src.word_checker import WordChecker


class TestWordChecker:
    """Tests for the WordChecker class."""

    @pytest.fixture(autouse=True)
    def setup_word_checker(self) -> None:
        """Fixture for creating a WordChecker instance."""
        self.word_checker = WordChecker(
            correct_word="Книга ",
            word_list=["книга", "киоск", "шторм", "гонка"],
            word_len=5,
        )

    def test_word_checker_init(self) -> None:
        """Check the initialization of WordChecker."""
        assert self.word_checker.correct_word == "книга"
        assert self.word_checker.word_len == self.word_checker.DEFAULT_WORD_LEN
        assert self.word_checker.word_list == ["книга", "киоск", "шторм", "гонка"]

    def test_assert_format_validation_valid(self) -> None:
        """Check the validation of the correct word."""
        self.word_checker.assert_format_validation("киоск")

    def test_assert_format_validation_short_length(self) -> None:
        """Check the validation of the too shor word."""
        with pytest.raises(WordLengthError):
            self.word_checker.assert_format_validation("кит")

    def test_assert_format_validation_long_length(self) -> None:
        """Check the validation of the too long word."""
        with pytest.raises(WordLengthError):
            self.word_checker.assert_format_validation("корпорация")

    def test_assert_format_validation_invalid_chars(self) -> None:
        """Check the validation of the English word."""
        with pytest.raises(FormatError):
            self.word_checker.assert_format_validation("plate")

    def test_assert_format_validation_unknown_word(self) -> None:
        """Check the validation of the incorrect word."""
        with pytest.raises(UnknownWordError):
            self.word_checker.assert_format_validation("абвгд")

    def test_check_guess_correct(self) -> None:
        """Check the mask of the correct word."""
        resulted_mask = self.word_checker.check_guess("книга")
        assert resulted_mask == "к н и г а "

    def test_check_guess_partial_match(self) -> None:
        """Check the mask of the partially correct word."""
        resulted_mask = self.word_checker.check_guess("гонка")
        assert resulted_mask == "+г+ * +н+ +к+ а "

    def test_check_guess_no_match(self) -> None:
        """Check the mask of the fully incorrect word."""
        resulted_mask = self.word_checker.check_guess("шторм")
        assert resulted_mask == "* * * * * "
