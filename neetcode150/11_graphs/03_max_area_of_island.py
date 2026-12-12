"""
Max Area of Island  [Medium]  LeetCode #695
https://leetcode.com/problems/max-area-of-island/
Pattern: Grid DFS returning area

Prompt:
    Given a grid of 0s (water) and 1s (land), an island is a group of 1s joined
    horizontally or vertically, and its area is how many cells it has. Return
    the area of the largest island, or 0 if there is no land.

Examples:
    max_area_of_island([[1, 1], [1, 0]]) -> 3
    max_area_of_island([[0, 0, 0, 0, 0, 0, 0, 0]]) -> 0
    max_area_of_island([[1, 0, 1], [0, 1, 0]]) -> 1

Constraints:
    - 1 <= rows, cols <= 50
    - Each cell is 0 or 1

Target complexity: O(rows * cols) time, O(rows * cols) worst-case space
Hint: Make the flood-fill DFS return 1 + the areas of its unvisited land neighbors.
"""

import copy


def max_area_of_island(grid: list[list[int]]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0], [0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0], [0, 1, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0]],), 6),
        (([[0, 0, 0, 0, 0, 0, 0, 0]],), 0),
        (([[1]],), 1),
        (([[1, 1], [1, 0]],), 3),
        (([[1, 0, 1], [0, 1, 0]],), 1),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = max_area_of_island(*copy.deepcopy(args))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  max_area_of_island{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
