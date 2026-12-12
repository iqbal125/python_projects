"""
Spiral Matrix  [Medium]  LeetCode #54
https://leetcode.com/problems/spiral-matrix/
Pattern: Boundary shrinking simulation

Prompt:
    Given an m x n matrix, return all its elements in clockwise spiral order, starting
    at the top-left corner and moving right first.

Examples:
    spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) -> [1, 2, 3, 6, 9, 8, 7, 4, 5]
    spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) -> [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

Constraints:
    - 1 <= m, n <= 10
    - -100 <= matrix[i][j] <= 100

Target complexity: O(m * n) time, O(1) extra space (besides output)
Hint: Keep top/bottom/left/right bounds and shrink one after each pass; watch single rows/columns.
"""


def spiral_order(matrix: list[list[int]]) -> list[int]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), [1, 2, 3, 6, 9, 8, 7, 4, 5]),
        (([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],), [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]),
        (([[1]],), [1]),
        (([[1], [2], [3]],), [1, 2, 3]),
        (([[1, 2, 3]],), [1, 2, 3]),
        (([[1, 2], [3, 4], [5, 6]],), [1, 2, 4, 6, 5, 3]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = spiral_order(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  spiral_order{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
