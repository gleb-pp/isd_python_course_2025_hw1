import pytest

from src.word_checker import WordChecker
from src.exceptions import WordLengthError, FormatError, UnknownWordError


@pytest.fixture
def word_checker():
    return WordChecker(
        correct_word="Книга ",
        word_list=["книга", "киоск", "шторм", "гонка"],
        word_len=5,
    )


def test_word_checker_init(word_checker) -> None:
    """Check the initialization of WordChecker."""
    assert word_checker.correct_word == "книга"
    assert word_checker.word_len == 5
    assert word_checker.word_list == ["книга", "киоск", "шторм", "гонка"]


def test_assert_format_validation_valid(word_checker) -> None:
    """Check the validation of the correct word."""
    word_checker.assert_format_validation("киоск")


def test_assert_format_validation_short_length(word_checker) -> None:
    """Check the validation of the too shor word."""
    with pytest.raises(WordLengthError):
        word_checker.assert_format_validation("кит")


def test_assert_format_validation_long_length(word_checker) -> None:
    """Check the validation of the too long word."""
    with pytest.raises(WordLengthError):
        word_checker.assert_format_validation("корпорация")


def test_assert_format_validation_invalid_chars(word_checker) -> None:
    """Check the validation of the English word."""
    with pytest.raises(FormatError):
        word_checker.assert_format_validation("plate")


def test_assert_format_validation_unknown_word(word_checker) -> None:
    """Check the validation of the incorrect word."""
    with pytest.raises(UnknownWordError):
        word_checker.assert_format_validation("абвгд")


def test_check_guess_correct(word_checker) -> None:
    """Check the mask of the correct word."""
    resulted_mask = word_checker.check_guess("книга")
    assert resulted_mask == "к н и г а "


def test_check_guess_partial_match(word_checker) -> None:
    """Check the mask of the partially correct word."""
    resulted_mask = word_checker.check_guess("гонка")
    assert resulted_mask == "+г+ * +н+ +к+ а "


def test_check_guess_no_match(word_checker) -> None:
    """Check the mask of the fully incorrect word."""
    resulted_mask = word_checker.check_guess("шторм")
    assert resulted_mask == "* * * * * "
