"""
Swim in Rising Water  [Hard]  LeetCode #778
https://leetcode.com/problems/swim-in-rising-water/
Pattern: Dijkstra / min-heap on max elevation along the path

Prompt:
    grid is an n x n map where grid[r][c] is the elevation of that cell; the
    values are a permutation of 0..n*n-1. At time t the water level everywhere
    is t, and you can swim between 4-directionally adjacent cells only if BOTH
    elevations are <= t (swimming itself takes no time). Starting at the top-left
    cell, return the smallest t at which you can reach the bottom-right cell.

Examples:
    swim_in_water([[0, 2], [1, 3]]) -> 3
    swim_in_water([[0, 1, 2, 3, 4],
                   [24, 23, 22, 21, 5],
                   [12, 13, 14, 15, 16],
                   [11, 17, 18, 19, 20],
                   [10, 9, 8, 7, 6]]) -> 16

Constraints:
    - 1 <= n <= 50
    - grid values are a permutation of 0 .. n*n - 1

Target complexity: O(n^2 log n) time, O(n^2) space
Hint: Always expand the reachable cell with the lowest elevation (min-heap); track the max elevation seen.
"""

import copy


def swim_in_water(grid: list[list[int]]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[0, 2], [1, 3]],), 3),
        (([[0, 1, 2, 3, 4], [24, 23, 22, 21, 5], [12, 13, 14, 15, 16], [11, 17, 18, 19, 20], [10, 9, 8, 7, 6]],), 16),
        (([[0]],), 0),
        (([[3, 2], [0, 1]],), 3),
        (([[0, 3, 8], [1, 2, 7], [4, 5, 6]],), 6),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = swim_in_water(*copy.deepcopy(args))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  swim_in_water{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
