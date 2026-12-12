"""
Rotate Image  [Medium]  LeetCode #48
https://leetcode.com/problems/rotate-image/
Pattern: Matrix transpose + reverse rows

Prompt:
    Rotate an n x n matrix 90 degrees clockwise IN PLACE. Do not allocate another
    matrix; modify the input and return None.

Examples:
    m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    rotate(m)  # m becomes [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

Constraints:
    - n == len(matrix) == len(matrix[i])
    - 1 <= n <= 20
    - -1000 <= matrix[i][j] <= 1000

Target complexity: O(n^2) time, O(1) extra space
Hint: A clockwise rotation equals a transpose followed by reversing each row.
"""

import copy


def rotate(matrix: list[list[int]]) -> None:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        # (input matrix,) -> matrix after the in-place rotation
        (([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
        (([[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],),
         [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]),
        (([[1]],), [[1]]),
        (([[1, 2], [3, 4]],), [[3, 1], [4, 2]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            matrix = copy.deepcopy(args[0])
            ret = rotate(matrix)
            got = matrix
            ok = ret is None and matrix == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  rotate{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
