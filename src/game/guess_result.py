from src.game.status import GameStatus


class GuessResult:
    """Represents the result of a guess in the game."""

    def __init__(
        self,
        mask: str,
        game_status: GameStatus,
        attempts_left: int,
        answer: str | None = None,
    ) -> None:
        self.mask = mask
        self.attempts_left = attempts_left
        self.game_status = game_status
        self.answer = answer
