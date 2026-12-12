"""
Pacific Atlantic Water Flow  [Medium]  LeetCode #417
https://leetcode.com/problems/pacific-atlantic-water-flow/
Pattern: Multi-source DFS/BFS from both oceans

Prompt:
    heights is an m x n island map. The Pacific touches the top and left edges;
    the Atlantic touches the bottom and right edges. Rain flows from a cell to a
    4-directional neighbor whose height is LESS THAN OR EQUAL to its own, and
    edge cells flow straight into the ocean(s) they touch.
    Return the coordinates [r, c] of every cell whose water can reach BOTH oceans.
    Any order is fine (tests sort).

Examples:
    pacific_atlantic([[1, 2, 2, 3, 5],
                      [3, 2, 3, 4, 4],
                      [2, 4, 5, 3, 1],
                      [6, 7, 1, 4, 5],
                      [5, 1, 1, 2, 4]])
        -> [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
    pacific_atlantic([[1]]) -> [[0, 0]]

Constraints:
    - 1 <= m, n <= 200
    - 0 <= heights[r][c] <= 10^5

Target complexity: O(m * n) time, O(m * n) space
Hint: Reverse the flow: from each ocean's border, climb to neighbors that are >= the current height.
"""

import copy


def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]],), [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]),
        (([[1]],), [[0, 0]]),
        (([[1, 1], [1, 1]],), [[0, 0], [0, 1], [1, 0], [1, 1]]),
        (([[3, 3, 3], [3, 1, 3], [0, 2, 4]],), [[0, 0], [0, 1], [0, 2], [1, 0], [1, 2], [2, 0], [2, 1], [2, 2]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = pacific_atlantic(*copy.deepcopy(args))
            ok = sorted(map(list, got)) == sorted(expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  pacific_atlantic{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
