"""
Longest Increasing Path in a Matrix  [Hard]  LeetCode #329
https://leetcode.com/problems/longest-increasing-path-in-a-matrix/
Pattern: DFS + memoization on a grid

Prompt:
    Given an m x n integer matrix, return the length (number of cells) of the longest
    path in which each step moves up, down, left, or right to a cell with a strictly
    larger value. No diagonal moves and no wrap-around.

Examples:
    longest_increasing_path([[9, 9, 4], [6, 6, 8], [2, 1, 1]]) -> 4   # 1 -> 2 -> 6 -> 9
    longest_increasing_path([[1]]) -> 1

Constraints:
    - 1 <= m, n <= 200
    - 0 <= matrix[i][j] <= 2^31 - 1

Target complexity: O(m * n) time, O(m * n) space
Hint: The longest path starting at a cell never changes - cache it.
"""


def longest_increasing_path(matrix: list[list[int]]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[9, 9, 4], [6, 6, 8], [2, 1, 1]],), 4),
        (([[3, 4, 5], [3, 2, 6], [2, 2, 1]],), 4),
        (([[1]],), 1),
        (([[1, 2]],), 2),
        (([[7, 7], [7, 7]],), 1),
        (([[1, 2, 3], [6, 5, 4], [7, 8, 9]],), 9),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = longest_increasing_path(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  longest_increasing_path{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
