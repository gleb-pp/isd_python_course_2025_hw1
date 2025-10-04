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

    def test__word_checker_init(self) -> None:
        """Check the initialization of WordChecker."""
        assert self.word_checker.correct_word == "книга"
        assert self.word_checker.word_len == self.word_checker.DEFAULT_WORD_LEN
        assert self.word_checker.word_list == ["книга", "киоск", "шторм", "гонка"]

    @pytest.mark.parametrize(
        ("word", "expected_exception"),
        [
            ("киоск", None),
            ("кит", WordLengthError),
            ("корпорация", WordLengthError),
            ("plate", FormatError),
            ("абвгд", UnknownWordError),
        ],
    )
    def test__assert_format_validation(
        self, word: str, expected_exception: type[Exception] | None
    ) -> None:
        """Check word format validation for various cases."""
        if expected_exception:
            with pytest.raises(expected_exception):
                self.word_checker.assert_format_validation(word)
        else:
            self.word_checker.assert_format_validation(word)

    @pytest.mark.parametrize(
        ("word", "expected_mask"),
        [
            ("книга", "к н и г а "),
            ("гонка", "+г+ * +н+ +к+ а "),
            ("шторм", "* * * * * "),
        ],
    )
    def test__check_guess(self, word: str, expected_mask: str) -> None:
        """Check the resulting mask of different input words."""
        resulted_mask = self.word_checker.check_guess(word)
        assert resulted_mask == expected_mask
