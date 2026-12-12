"""
Snake and Ladder  [Easy]
Concepts: dependency injection (Dice protocol for deterministic tests), validation, turn management, queue of players

Prompt:
    "Design a Snake and Ladder game for multiple players. The board has snakes
    and ladders; players take turns rolling a die. First to reach the last
    square exactly wins."

Requirements:
    1. Board(size, snakes, ladders): snakes map head -> tail (head > tail),
       ladders map bottom -> top (bottom < top). All squares within 1..size-1.
       Invalid config -> ValueError: wrong direction, out of range, a square used
       by two snakes/ladders (as start or end), or anything on the last square.
    2. Game(board, players, dice): >= 2 players, names unique, else ValueError.
       Players start at position 0 (off the board) and play in the given order.
    3. play_turn() -> TurnResult(player, roll, start, end):
         - new = start + roll; if new > size the player stays where they are
         - landing on a snake head moves to its tail; landing on a ladder bottom
           moves to its top (single jump, no chaining needed by validation)
         - landing exactly on `size` wins; the game ends
    4. play_turn() after the game is over -> RuntimeError.
    5. positions() returns {player: position}; winner is None until someone wins.
    6. Dice is a Protocol with roll() -> int, so tests can inject fixed rolls.

Out of scope / assumptions:
    - Extra turn on 6, three-6s rule, UI.

Follow-ups (discuss or extend):
    - Multiple dice; different dice strategies (crooked dice = Strategy).
    - Continue the game until all but one player finish (ranking).
    - How would you generate a random but valid board?

Suggested entities (try first without peeking!):
    Dice (Protocol), RandomDice  - roll()
    Board                        - size, jumps dict (snakes + ladders), validation
    TurnResult (dataclass)       - what happened in one turn
    Game                         - players queue, positions, winner
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Protocol


class Dice(Protocol):
    def roll(self) -> int: ...


class RandomDice:
    def __init__(self, faces: int = 6, rng: random.Random | None = None) -> None:
        raise NotImplementedError

    def roll(self) -> int:
        raise NotImplementedError


@dataclass(frozen=True)
class TurnResult:
    player: str
    roll: int
    start: int
    end: int


class Board:
    def __init__(self, size: int, snakes: dict[int, int], ladders: dict[int, int]) -> None:
        """Validate configuration (see requirements) and store jumps."""
        raise NotImplementedError

    def destination(self, square: int) -> int:
        """Where a player landing on `square` ends up after snake/ladder."""
        raise NotImplementedError


class Game:
    def __init__(self, board: Board, players: list[str], dice: Dice) -> None:
        raise NotImplementedError

    @property
    def winner(self) -> str | None:
        raise NotImplementedError

    def positions(self) -> dict[str, int]:
        raise NotImplementedError

    def play_turn(self) -> TurnResult:
        raise NotImplementedError


# ---- scenario tests
class ScriptedDice:
    """Test double: returns pre-programmed rolls."""

    def __init__(self, rolls: list[int]) -> None:
        self._rolls = list(rolls)

    def roll(self) -> int:
        return self._rolls.pop(0)


def run_scenario() -> None:
    for snakes, ladders in [
        ({5: 9}, {}),  # snake going up
        ({}, {9: 5}),  # ladder going down
        ({25: 3}, {}),  # out of range
        ({20: 3}, {}),  # on the last square
        ({15: 3}, {3: 12}),  # square 3 used twice
    ]:
        try:
            Board(20, snakes, ladders)
            raise AssertionError(f"invalid board accepted: {snakes} {ladders}")
        except ValueError:
            pass

    board = Board(20, snakes={17: 4}, ladders={3: 12})
    assert board.destination(3) == 12 and board.destination(17) == 4 and board.destination(5) == 5

    try:
        Game(board, ["solo"], ScriptedDice([]))
        raise AssertionError("need >= 2 players")
    except ValueError:
        pass

    dice = ScriptedDice([3, 5, 5, 6, 6, 6, 6, 6, 6, 2, 4])
    game = Game(board, ["A", "B"], dice)
    assert game.positions() == {"A": 0, "B": 0} and game.winner is None

    assert game.play_turn() == TurnResult("A", 3, 0, 12)  # ladder 3 -> 12
    assert game.play_turn() == TurnResult("B", 5, 0, 5)
    assert game.play_turn() == TurnResult("A", 5, 12, 4)  # snake 17 -> 4
    assert game.play_turn() == TurnResult("B", 6, 5, 11)
    assert game.play_turn() == TurnResult("A", 6, 4, 10)
    assert game.play_turn() == TurnResult("B", 6, 11, 4)  # snake again
    assert game.play_turn() == TurnResult("A", 6, 10, 16)
    assert game.play_turn() == TurnResult("B", 6, 4, 10)
    assert game.play_turn() == TurnResult("A", 6, 16, 16)  # 22 > 20: stay
    assert game.play_turn() == TurnResult("B", 2, 10, 12)
    assert game.winner is None
    assert game.play_turn() == TurnResult("A", 4, 16, 20)  # exact -> win
    assert game.winner == "A"
    assert game.positions() == {"A": 20, "B": 12}

    try:
        game.play_turn()
        raise AssertionError("game is over")
    except RuntimeError:
        pass

    d = RandomDice(6, random.Random(42))
    assert all(1 <= d.roll() <= 6 for _ in range(100))
    print("snake and ladder scenario passed")


if __name__ == "__main__":
    run_scenario()
