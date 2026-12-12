"""
Chess (piece rules + board + move validation)  [Hard]
Concepts: polymorphism (one class per piece), template method / shared sliding logic, check detection via simulation, immutable value objects

Prompt:
    "Design a chess game. Scope it to the board, the pieces and validating
    moves: a move must follow the piece's rules, not jump over pieces (except
    knights), and must not leave your own king in check. Detect checkmate."

Requirements:
    1. Squares use algebraic notation "a1".."h8" (file a-h, rank 1-8).
       White starts on ranks 1-2. Invalid square text -> ValueError.
    2. Game() sets up the standard initial position, white to move.
       Game(board, turn) allows custom positions (Board() is empty;
       board.place(square, piece)).
    3. Piece rules:
         - King: one square any direction
         - Queen: rook + bishop lines; Rook: ranks/files; Bishop: diagonals
           (sliding pieces stop at the first occupied square; can capture it
           if it's an enemy)
         - Knight: L-shape, jumps over pieces
         - Pawn: one forward onto an empty square; two forward from its start
           rank if both squares are empty; captures one diagonal-forward
    4. legal_moves(square) -> set of destination squares for the piece there
       (empty set if no piece). Must exclude moves that leave own king in check.
    5. move(src, dst): raises IllegalMoveError if no piece at src, not that
       color's turn, or dst not in legal_moves(src). Otherwise moves (capturing
       any enemy piece on dst) and switches turn. Returns the captured Piece or None.
    6. is_in_check(color), is_checkmate(color) (in check and no legal moves),
       is_stalemate(color) (not in check and no legal moves).
    7. piece_at(square) -> Piece | None; Piece has `color` and `kind`.

Out of scope / assumptions:
    - Castling, en passant, promotion (a pawn on the last rank just stays a
      pawn), draw rules (50-move, repetition), clocks, PGN.

Follow-ups (discuss or extend):
    - Add castling / en passant / promotion: where does the extra state live
      (has_moved flags, last move)? Does Move become a class (Command, undo)?
    - Undo/redo via Command pattern with captured piece memory.
    - Performance: bitboards, incremental attack maps instead of simulation.
    - Online play: game server owns state; validating client moves; timers.

Suggested entities (try first without peeking!):
    Color, PieceType (enums); Position (file, rank) value object
    Piece (ABC) + King/Queen/Rook/Bishop/Knight/Pawn - pseudo-legal targets
    Board            - 8x8 grid, place/remove/get, path helpers
    Game             - turn, legal move filtering (simulate + check test), status
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum


class Color(Enum):
    WHITE = "white"
    BLACK = "black"

    @property
    def opponent(self) -> Color:
        return Color.BLACK if self is Color.WHITE else Color.WHITE


class PieceType(Enum):
    KING = "K"
    QUEEN = "Q"
    ROOK = "R"
    BISHOP = "B"
    KNIGHT = "N"
    PAWN = "P"


class IllegalMoveError(Exception):
    pass


@dataclass(frozen=True)
class Position:
    file: int  # 0..7 for a..h
    rank: int  # 0..7 for 1..8

    @staticmethod
    def parse(square: str) -> Position:
        """'e4' -> Position(4, 3). Invalid -> ValueError."""
        raise NotImplementedError

    def __str__(self) -> str:
        raise NotImplementedError


class Piece(ABC):
    kind: PieceType

    def __init__(self, color: Color) -> None:
        self.color = color

    @abstractmethod
    def targets(self, board: Board, pos: Position) -> set[Position]:
        """Pseudo-legal destinations (piece rules + blocking + no own-capture),
        ignoring whether the own king ends up in check."""


class King(Piece):
    kind = PieceType.KING

    def targets(self, board: Board, pos: Position) -> set[Position]:
        raise NotImplementedError


class Queen(Piece):
    kind = PieceType.QUEEN

    def targets(self, board: Board, pos: Position) -> set[Position]:
        raise NotImplementedError


class Rook(Piece):
    kind = PieceType.ROOK

    def targets(self, board: Board, pos: Position) -> set[Position]:
        raise NotImplementedError


class Bishop(Piece):
    kind = PieceType.BISHOP

    def targets(self, board: Board, pos: Position) -> set[Position]:
        raise NotImplementedError


class Knight(Piece):
    kind = PieceType.KNIGHT

    def targets(self, board: Board, pos: Position) -> set[Position]:
        raise NotImplementedError


class Pawn(Piece):
    kind = PieceType.PAWN

    def targets(self, board: Board, pos: Position) -> set[Position]:
        raise NotImplementedError


class Board:
    def __init__(self) -> None:
        """Empty 8x8 board."""
        raise NotImplementedError

    @classmethod
    def standard(cls) -> Board:
        raise NotImplementedError

    def place(self, square: str, piece: Piece) -> None:
        raise NotImplementedError

    def get(self, pos: Position) -> Piece | None:
        raise NotImplementedError


class Game:
    def __init__(self, board: Board | None = None, turn: Color = Color.WHITE) -> None:
        raise NotImplementedError

    @property
    def turn(self) -> Color:
        raise NotImplementedError

    def piece_at(self, square: str) -> Piece | None:
        raise NotImplementedError

    def legal_moves(self, square: str) -> set[str]:
        raise NotImplementedError

    def move(self, src: str, dst: str) -> Piece | None:
        raise NotImplementedError

    def is_in_check(self, color: Color) -> bool:
        raise NotImplementedError

    def is_checkmate(self, color: Color) -> bool:
        raise NotImplementedError

    def is_stalemate(self, color: Color) -> bool:
        raise NotImplementedError


# ---- scenario tests
def run_scenario() -> None:
    def expect_illegal(g: Game, src: str, dst: str) -> None:
        try:
            g.move(src, dst)
            raise AssertionError(f"{src}->{dst} should be illegal")
        except IllegalMoveError:
            pass

    assert Position.parse("a1") == Position(0, 0) and Position.parse("h8") == Position(7, 7)
    assert str(Position(4, 3)) == "e4"
    for bad in ["i1", "a9", "a0", "", "e44"]:
        try:
            Position.parse(bad)
            raise AssertionError(f"invalid square {bad!r}")
        except ValueError:
            pass

    g = Game()
    assert g.turn == Color.WHITE
    p = g.piece_at("g1")
    assert p is not None and p.kind == PieceType.KNIGHT and p.color == Color.WHITE
    assert g.piece_at("e4") is None
    assert g.piece_at("d8").kind == PieceType.QUEEN  # type: ignore[union-attr]

    assert g.legal_moves("g1") == {"f3", "h3"}  # knight jumps
    assert g.legal_moves("e2") == {"e3", "e4"}  # pawn single/double
    assert g.legal_moves("c1") == set()  # bishop blocked
    assert g.legal_moves("e4") == set()  # empty square

    expect_illegal(g, "e7", "e5")  # black can't move first
    expect_illegal(g, "e2", "e5")
    expect_illegal(g, "a1", "a3")  # rook blocked by pawn
    expect_illegal(g, "e4", "e5")  # no piece

    assert g.move("e2", "e4") is None
    assert g.turn == Color.BLACK
    g.move("d7", "d5")
    assert g.legal_moves("e4") == {"e5", "d5"}  # forward or diagonal capture
    captured = g.move("e4", "d5")
    assert captured is not None and captured.kind == PieceType.PAWN and captured.color == Color.BLACK
    assert g.piece_at("d5").color == Color.WHITE  # type: ignore[union-attr]

    # black queen now sees d5 along the d-file
    assert "d5" in g.legal_moves("d8") and "d4" not in g.legal_moves("d8")

    # Fool's mate
    f = Game()
    f.move("f2", "f3")
    f.move("e7", "e5")
    f.move("g2", "g4")
    assert not f.is_in_check(Color.WHITE)
    f.move("d8", "h4")
    assert f.is_in_check(Color.WHITE)
    assert f.is_checkmate(Color.WHITE)
    assert not f.is_checkmate(Color.BLACK)

    # pinned rook may only move along the pin line
    b = Board()
    b.place("e1", King(Color.WHITE))
    b.place("e2", Rook(Color.WHITE))
    b.place("e8", Rook(Color.BLACK))
    b.place("a8", King(Color.BLACK))
    pin = Game(b, Color.WHITE)
    assert pin.legal_moves("e2") == {"e3", "e4", "e5", "e6", "e7", "e8"}
    expect_illegal(pin, "e2", "d2")
    assert pin.legal_moves("e1") == {"d1", "f1", "d2", "f2"}

    # king can't step into check; stalemate detection
    s = Board()
    s.place("a8", King(Color.BLACK))
    s.place("b6", Queen(Color.WHITE))
    s.place("h1", King(Color.WHITE))
    stale = Game(s, Color.BLACK)
    assert stale.legal_moves("a8") == set()
    assert not stale.is_in_check(Color.BLACK)
    assert stale.is_stalemate(Color.BLACK) and not stale.is_checkmate(Color.BLACK)

    # must resolve check: only moves that get out of check are legal
    c = Board()
    c.place("e1", King(Color.WHITE))
    c.place("a2", Rook(Color.WHITE))
    c.place("e8", Rook(Color.BLACK))
    c.place("h8", King(Color.BLACK))
    chk = Game(c, Color.WHITE)
    assert chk.is_in_check(Color.WHITE)
    assert chk.legal_moves("a2") == {"e2"}  # block
    print("chess scenario passed")


if __name__ == "__main__":
    run_scenario()
