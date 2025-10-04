from random import choice

from src.exceptions import GameFinishedError
from src.game.guess import Guess
from src.game.guess_result import GuessResult
from src.game.status import GameStatus
from src.word_checker import WordChecker
from src.words import WORDS


class GameEngine:
    """Class for managing the game logic and state."""

    DEFAULT_WORD_LEN = 5
    DEFAULT_MAX_ATTEMPTS = 6

    def __init__(
        self,
        word_len: int | None = DEFAULT_WORD_LEN,
        max_attempts: int | None = DEFAULT_MAX_ATTEMPTS,
    ) -> None:
        self.word_len = self.DEFAULT_WORD_LEN if word_len is None else word_len
        self.max_attempts = (
            self.DEFAULT_MAX_ATTEMPTS if max_attempts is None else max_attempts
        )
        self._generate_word()

    def _generate_word(self) -> None:
        """Generate a random word from the word list."""
        words = [word for word in WORDS if len(word) == self.word_len]
        self.word = choice(words)
        self.word_checker = WordChecker(self.word, words, self.word_len)

    def guess(self, guess: Guess) -> GuessResult:
        """Process a guessed word and return the masked result."""
        # check if the game is already finished
        if guess.game_status != GameStatus.ONGOING:
            raise GameFinishedError

        # validate and check the guess
        self.word_checker.assert_format_validation(guess.word)
        resulted_mask = self.word_checker.check_guess(guess.word)
        guess.attempts_left -= 1

        # update game status
        if guess.attempts_left <= 0:
            guess.game_status = GameStatus.LOSE
        if guess.word.strip().lower() == self.word:
            guess.game_status = GameStatus.WIN

        # return the result
        return GuessResult(
            mask=resulted_mask,
            attempts_left=guess.attempts_left,
            game_status=guess.game_status,
            answer=self.word if guess.game_status != GameStatus.ONGOING else None,
        )
