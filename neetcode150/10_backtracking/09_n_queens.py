"""
N-Queens  [Hard]  LeetCode #51
https://leetcode.com/problems/n-queens/
Pattern: Backtracking with column / diagonal sets

Prompt:
    Place n queens on an n x n chessboard so that no two attack each other (no
    shared row, column, or diagonal). Return every distinct solution. Each
    solution is a list of n strings, one per row, using 'Q' for a queen and '.'
    for an empty square. Solutions may be listed in any order (tests sort).

Examples:
    solve_n_queens(4) -> [[".Q..", "...Q", "Q...", "..Q."],
                          ["..Q.", "Q...", "...Q", ".Q.."]]
    solve_n_queens(1) -> [["Q"]]
    solve_n_queens(2) -> []

Constraints:
    - 1 <= n <= 9

Target complexity: O(n!) time, O(n) extra space
Hint: Place one queen per row; track used columns, (r - c) diagonals and (r + c) anti-diagonals in sets.
"""


def solve_n_queens(n: int) -> list[list[str]]:
    pass


# ---------------------------------------------------------------- tests
def _norm(lists: list[list]) -> list[list]:
    """Outer order does not matter (inner order does), so sort only the outer list."""
    return sorted(list(x) for x in lists)


def run_tests() -> bool:
    cases = [
        ((4,), [[".Q..", "...Q", "Q...", "..Q."], ["..Q.", "Q...", "...Q", ".Q.."]]),
        ((1,), [["Q"]]),
        ((2,), []),
        ((3,), []),
        ((6,), [[".Q....", "...Q..", ".....Q", "Q.....", "..Q...", "....Q."], ["..Q...", ".....Q", ".Q....", "....Q.", "Q.....", "...Q.."], ["...Q..", "Q.....", "....Q.", ".Q....", ".....Q", "..Q..."], ["....Q.", "..Q...", "Q.....", ".....Q", "...Q..", ".Q...."]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = solve_n_queens(*args)
            ok = _norm(got) == _norm(expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  solve_n_queens{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
