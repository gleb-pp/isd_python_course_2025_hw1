from enum import Enum


class GameStatus(Enum):
    """Game status enumeration."""

    WIN = "win"
    LOSE = "lose"
    ONGOING = "ongoing"
