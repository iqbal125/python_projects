"""
Search a 2D Matrix  [Medium]  LeetCode #74
https://leetcode.com/problems/search-a-2d-matrix/
Pattern: Binary search over a virtually flattened matrix

Prompt:
    `matrix` has m rows and n columns. Each row is sorted ascending, and each row's
    first value is larger than the previous row's last value. Return True if `target` is
    in the matrix. Aim for O(log(m * n)).

Examples:
    search_matrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3) -> True
    search_matrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13) -> False

Constraints:
    - 1 <= m, n <= 100
    - -10^4 <= matrix[i][j], target <= 10^4

Target complexity: O(log(m * n)) time, O(1) space
Hint: Pretend it's one sorted list of length m * n: index k lives at (k // n, k % n).
"""


def search_matrix(matrix: list[list[int]], target: int) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3), True),
        (([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13), False),
        (([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 60), True),
        (([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 0), False),
        (([[1]], 1), True),
        (([[1, 3]], 2), False),
        (([[1], [3]], 3), True),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = search_matrix(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  search_matrix{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
