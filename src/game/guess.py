from src.game.status import GameStatus


class Guess:
    """Represents a guess made by the player."""

    def __init__(self, word: str, game_status: GameStatus, attempts_left: int) -> None:
        self.word = word
        self.attempts_left = attempts_left
        self.game_status = game_status
