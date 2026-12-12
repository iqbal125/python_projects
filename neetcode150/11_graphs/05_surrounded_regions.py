"""
Surrounded Regions  [Medium]  LeetCode #130
https://leetcode.com/problems/surrounded-regions/
Pattern: Border DFS (mark safe cells, flip the rest)

Prompt:
    board is an m x n grid of "X" and "O". A region is a group of "O" cells
    connected horizontally/vertically. A region is captured if none of its cells
    is on the border of the board; capture it by turning all its cells into "X".
    Modify board IN PLACE and return nothing.

Examples:
    board = [["X","X","X","X"],
             ["X","O","O","X"],
             ["X","X","O","X"],
             ["X","O","X","X"]]
    solve(board)   # board becomes:
    [["X","X","X","X"],
     ["X","X","X","X"],
     ["X","X","X","X"],
     ["X","O","X","X"]]      # bottom "O" touches the border, so it survives

Constraints:
    - 1 <= m, n <= 200
    - Each cell is "X" or "O"

Target complexity: O(m * n) time, O(m * n) worst-case space
Hint: Instead of finding surrounded regions, find the ones touching the border and protect them.
"""

import copy


def solve(board: list[list[str]]) -> None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([["X", "X", "X", "X"], ["X", "O", "O", "X"], ["X", "X", "O", "X"], ["X", "O", "X", "X"]],), [["X", "X", "X", "X"], ["X", "X", "X", "X"], ["X", "X", "X", "X"], ["X", "O", "X", "X"]]),
        (([["X"]],), [["X"]]),
        (([["O", "O"], ["O", "O"]],), [["O", "O"], ["O", "O"]]),
        (([["X", "X", "X"], ["X", "O", "X"], ["X", "X", "X"]],), [["X", "X", "X"], ["X", "X", "X"], ["X", "X", "X"]]),
        (([["X", "O", "X", "X"], ["X", "O", "O", "X"], ["X", "X", "X", "X"], ["X", "O", "O", "X"], ["X", "X", "X", "X"]],), [["X", "O", "X", "X"], ["X", "O", "O", "X"], ["X", "X", "X", "X"], ["X", "X", "X", "X"], ["X", "X", "X", "X"]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            board = copy.deepcopy(args[0])
            ret = solve(board)
            got = board
            ok = ret is None and got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  solve{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
