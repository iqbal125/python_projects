"""
Tic-Tac-Toe (N x N)  [Easy]
Concepts: O(1) win detection with row/col/diagonal counters, enums, input validation, game state

Prompt:
    "Design Tic-Tac-Toe for an N x N board, two players. After each move,
    tell me whether someone has won. Can you make the win check O(1)?"

Requirements:
    1. TicTacToe(n), n >= 3 else ValueError. Player.X always moves first, then
       players alternate.
    2. move(row, col, player) places a mark and returns the new GameStatus.
    3. A player wins by filling an entire row, column, or either diagonal.
    4. DRAW when the board is full with no winner.
    5. Invalid moves raise InvalidMoveError and do not change the state:
       out of bounds, occupied cell, wrong player's turn, game already over.
    6. Win detection must be O(1) per move (no board scanning).
    7. `status` and `current_player` are readable; cell(row, col) returns
       the Player at that cell or None.

Out of scope / assumptions:
    - AI opponent, UI, undo.

Follow-ups (discuss or extend):
    - K-in-a-row on an N x N board (Gomoku): O(1) no longer works; check
      only lines through the last move -> O(K).
    - More than two players.
    - Undo (Command pattern + reversible counters).
    - Online multiplayer: who owns the game state? concurrency on move().

Suggested entities (try first without peeking!):
    Player (enum)       - X, O
    GameStatus (enum)   - IN_PROGRESS, X_WON, O_WON, DRAW
    Board               - grid + occupancy
    TicTacToe           - turn order, counters (rows, cols, diag, anti), status
"""

from __future__ import annotations

from enum import Enum


class Player(Enum):
    X = "X"
    O = "O"  # noqa: E741


class GameStatus(Enum):
    IN_PROGRESS = "in_progress"
    X_WON = "x_won"
    O_WON = "o_won"
    DRAW = "draw"


class InvalidMoveError(Exception):
    pass


class TicTacToe:
    def __init__(self, n: int = 3) -> None:
        raise NotImplementedError

    @property
    def status(self) -> GameStatus:
        raise NotImplementedError

    @property
    def current_player(self) -> Player:
        raise NotImplementedError

    def cell(self, row: int, col: int) -> Player | None:
        raise NotImplementedError

    def move(self, row: int, col: int, player: Player) -> GameStatus:
        """Validate, place, update counters in O(1), return status."""
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    def expect_invalid(game: TicTacToe, r: int, c: int, p: Player) -> None:
        try:
            game.move(r, c, p)
            raise AssertionError(f"move {(r, c, p)} should be invalid")
        except InvalidMoveError:
            pass

    try:
        TicTacToe(2)
        raise AssertionError("n must be >= 3")
    except ValueError:
        pass

    g = TicTacToe(3)
    assert g.status == GameStatus.IN_PROGRESS and g.current_player == Player.X
    expect_invalid(g, 0, 0, Player.O)  # X goes first
    assert g.move(0, 0, Player.X) == GameStatus.IN_PROGRESS
    assert g.cell(0, 0) == Player.X and g.cell(1, 1) is None
    expect_invalid(g, 0, 0, Player.O)  # occupied
    expect_invalid(g, 3, 0, Player.O)  # out of bounds
    expect_invalid(g, -1, 0, Player.O)
    assert g.current_player == Player.O  # failed moves didn't change turn
    g.move(1, 1, Player.O)
    g.move(0, 1, Player.X)
    g.move(2, 2, Player.O)
    assert g.move(0, 2, Player.X) == GameStatus.X_WON  # top row
    assert g.status == GameStatus.X_WON
    expect_invalid(g, 2, 0, Player.O)  # game over

    # column win for O
    g = TicTacToe(3)
    for r, c, p in [(0, 0, Player.X), (0, 1, Player.O), (1, 0, Player.X), (1, 1, Player.O), (2, 2, Player.X)]:
        g.move(r, c, p)
    assert g.move(2, 1, Player.O) == GameStatus.O_WON

    # anti-diagonal on 4x4
    g = TicTacToe(4)
    moves = [(0, 3, Player.X), (0, 0, Player.O), (1, 2, Player.X), (1, 1, Player.O),
             (2, 1, Player.X), (3, 3, Player.O), (3, 0, Player.X)]
    statuses = [g.move(r, c, p) for r, c, p in moves]
    assert statuses[-1] == GameStatus.X_WON and set(statuses[:-1]) == {GameStatus.IN_PROGRESS}

    # draw
    g = TicTacToe(3)
    # X O X / X O O / O X X
    seq = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 0), (1, 2), (2, 1), (2, 0), (2, 2)]
    player = Player.X
    result = GameStatus.IN_PROGRESS
    for r, c in seq:
        result = g.move(r, c, player)
        player = Player.O if player == Player.X else Player.X
    assert result == GameStatus.DRAW
    print("tic-tac-toe scenario passed")


if __name__ == "__main__":
    run_scenario()
