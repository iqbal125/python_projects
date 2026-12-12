"""
Number of Islands  [Medium]  LeetCode #200
https://leetcode.com/problems/number-of-islands/
Pattern: Grid DFS / BFS flood fill

Prompt:
    Given a grid of "1" (land) and "0" (water) strings, count the islands. An
    island is a group of land cells connected horizontally or vertically.
    Everything outside the grid is water.

Examples:
    num_islands([["1","1","1","1","0"],
                 ["1","1","0","1","0"],
                 ["1","1","0","0","0"],
                 ["0","0","0","0","0"]]) -> 1
    num_islands([["1","1","0","0","0"],
                 ["1","1","0","0","0"],
                 ["0","0","1","0","0"],
                 ["0","0","0","1","1"]]) -> 3

Constraints:
    - 1 <= rows, cols <= 300
    - Each cell is "0" or "1"

Target complexity: O(rows * cols) time, O(rows * cols) worst-case space
Hint: Scan the grid; each unvisited land cell starts a new island, flood-fill it so it isn't counted again.
"""

import copy


def num_islands(grid: list[list[str]]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([["1", "1", "1", "1", "0"], ["1", "1", "0", "1", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "0", "0", "0"]],), 1),
        (([["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]],), 3),
        (([["0"]],), 0),
        (([["1"]],), 1),
        (([["1", "0", "1"], ["0", "1", "0"], ["1", "0", "1"]],), 5),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = num_islands(*copy.deepcopy(args))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  num_islands{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
