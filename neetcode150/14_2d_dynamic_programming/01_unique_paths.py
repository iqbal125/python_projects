"""
Unique Paths  [Medium]  LeetCode #62
https://leetcode.com/problems/unique-paths/
Pattern: 2D grid DP

Prompt:
    A robot starts in the top-left cell of an m x n grid and wants to reach the
    bottom-right cell. It may only move right or down. Return how many distinct paths
    exist.

Examples:
    unique_paths(3, 7) -> 28
    unique_paths(3, 2) -> 3

Constraints:
    - 1 <= m, n <= 100
    - the answer is at most 2 * 10^9

Target complexity: O(m * n) time, O(n) space
Hint: Paths into a cell = paths into the cell above + paths into the cell to the left.
"""


def unique_paths(m: int, n: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((3, 7), 28),
        ((3, 2), 3),
        ((1, 1), 1),
        ((1, 5), 1),
        ((10, 10), 48620),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = unique_paths(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  unique_paths{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
