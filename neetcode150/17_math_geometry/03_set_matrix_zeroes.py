"""
Set Matrix Zeroes  [Medium]  LeetCode #73
https://leetcode.com/problems/set-matrix-zeroes/
Pattern: Use first row/column as markers

Prompt:
    Given an m x n integer matrix, whenever a cell is 0, set its entire row and entire
    column to 0. Do it IN PLACE and return None. Only zeros present in the ORIGINAL
    matrix trigger clearing.

Examples:
    m = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    set_zeroes(m)  # m becomes [[1, 0, 1], [0, 0, 0], [1, 0, 1]]

Constraints:
    - 1 <= m, n <= 200
    - -2^31 <= matrix[i][j] <= 2^31 - 1
    - follow-up: O(1) extra space

Target complexity: O(m * n) time, O(1) extra space
Hint: Store the 'zero this row/column' flags in row 0 and column 0, with one extra flag for the corner overlap.
"""

import copy


def set_zeroes(matrix: list[list[int]]) -> None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        # (input matrix,) -> matrix after the in-place update
        (([[1, 1, 1], [1, 0, 1], [1, 1, 1]],), [[1, 0, 1], [0, 0, 0], [1, 0, 1]]),
        (([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]],), [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]),
        (([[1]],), [[1]]),
        (([[0]],), [[0]]),
        (([[1, 0]],), [[0, 0]]),
        (([[1, 2, 3], [4, 5, 6], [7, 8, 0]],), [[1, 2, 0], [4, 5, 0], [0, 0, 0]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            matrix = copy.deepcopy(args[0])
            ret = set_zeroes(matrix)
            got = matrix
            ok = ret is None and matrix == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  set_zeroes{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
