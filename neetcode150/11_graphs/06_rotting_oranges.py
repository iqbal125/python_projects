"""
Rotting Oranges  [Medium]  LeetCode #994
https://leetcode.com/problems/rotting-oranges/
Pattern: Multi-source BFS (minutes = BFS levels)

Prompt:
    Each grid cell is 0 (empty), 1 (fresh orange) or 2 (rotten orange). Every
    minute, each fresh orange that is 4-directionally adjacent to a rotten one
    becomes rotten. Return the minimum number of minutes until no fresh orange
    remains, or -1 if some fresh orange can never rot. (No fresh oranges at the
    start -> 0.)

Examples:
    oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) -> 4
    oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) -> -1
    oranges_rotting([[0, 2]]) -> 0

Constraints:
    - 1 <= rows, cols <= 10
    - Each cell is 0, 1 or 2

Target complexity: O(rows * cols) time, O(rows * cols) space
Hint: Put ALL rotten oranges in the queue first, then BFS one minute (level) at a time.
"""

import copy


def oranges_rotting(grid: list[list[int]]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[2, 1, 1], [1, 1, 0], [0, 1, 1]],), 4),
        (([[2, 1, 1], [0, 1, 1], [1, 0, 1]],), -1),
        (([[0, 2]],), 0),
        (([[0]],), 0),
        (([[1]],), -1),
        (([[2, 1, 1], [1, 1, 1], [0, 1, 2]],), 2),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = oranges_rotting(*copy.deepcopy(args))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  oranges_rotting{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
