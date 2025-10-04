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
        "word, expected_exception",
        [
            ("киоск", None),                     # valid word
            ("кит", WordLengthError),            # too short
            ("корпорация", WordLengthError),     # too long
            ("plate", FormatError),              # invalid chars
            ("абвгд", UnknownWordError),         # unknown word
        ],
    )
    def test__assert_format_validation(self, word, expected_exception):
        """Check word format validation for various cases."""
        if expected_exception:
            with pytest.raises(expected_exception):
                self.word_checker.assert_format_validation(word)
        else:
            self.word_checker.assert_format_validation(word)

    @pytest.mark.parametrize(
        "word, expected_mask",
        [
            ("книга", "к н и г а "),        # correct word
            ("гонка", "+г+ * +н+ +к+ а "),  # partially correct word
            ("шторм", "* * * * * ")         # fully incorrect word
        ],
    )
    def test__check_guess(self, word, expected_mask) -> None:
        """Check the resulting mask of different input words."""
        resulted_mask = self.word_checker.check_guess(word)
        assert resulted_mask == expected_mask
