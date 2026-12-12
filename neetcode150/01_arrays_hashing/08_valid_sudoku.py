"""
Valid Sudoku  [Medium]  LeetCode #36
https://leetcode.com/problems/valid-sudoku/
Pattern: Hash sets per row / column / 3x3 box

Prompt:
    You get a 9x9 Sudoku board as a list of 9 rows, each a list of 9 one-character
    strings: a digit '1'-'9' or '.' for an empty cell. Return True if the filled-in
    cells break no rule: no digit repeats within a row, within a column, or within any
    of the nine 3x3 boxes.

    Only the filled cells are checked - the board does not have to be solvable.

Examples:
    is_valid_sudoku(<the classic LeetCode example board>) -> True
    is_valid_sudoku(<same board with a second '8' in the top-left box>) -> False

Constraints:
    - len(board) == 9 and len(board[i]) == 9
    - board[i][j] is a digit '1'-'9' or '.'

Target complexity: O(81) = O(1) time and space
Hint: Cell (r, c) belongs to box (r // 3, c // 3).
"""


def is_valid_sudoku(board: list[list[str]]) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    def board(rows: list[str]) -> list[list[str]]:
        return [list(r) for r in rows]

    example = [
        "53..7....",
        "6..195...",
        ".98....6.",
        "8...6...3",
        "4..8.3..1",
        "7...2...6",
        ".6....28.",
        "...419..5",
        "....8..79",
    ]
    empty = ["........."] * 9
    cases = [
        ((board(example),), True),
        ((board(["83..7...."] + example[1:]),), False),  # two 8s in column 0 and top-left box
        ((board(empty),), True),
        ((board(["11......."] + empty[1:]),), False),  # row repeat
        ((board(["9........"] + empty[1:5] + ["9........"] + empty[6:]),), False),  # column repeat
        ((board(["1........", ".1......."] + empty[2:]),), False),  # box repeat only
        ((board(["1........", "...1....."] + empty[2:]),), True),  # different row/col/box
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = is_valid_sudoku(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  is_valid_sudoku({'|'.join(''.join(r) for r in args[0])!r}) -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
