"""
K Closest Points to Origin  [Medium]  LeetCode #973
https://leetcode.com/problems/k-closest-points-to-origin/
Pattern: Heap (or quickselect) by squared distance

Prompt:
    Given a list of points [x, y] on a plane and an integer k, return the k
    points closest to the origin (0, 0) by Euclidean distance.
    The answer is guaranteed to be unique as a set; return the points in any
    order (the tests sort before comparing).

Examples:
    k_closest([[1, 3], [-2, 2]], 1) -> [[-2, 2]]
    k_closest([[3, 3], [5, -1], [-2, 4]], 2) -> [[3, 3], [-2, 4]]

Constraints:
    - 1 <= k <= len(points) <= 10^4
    - -10^4 <= x, y <= 10^4

Target complexity: O(n log k) time, O(k) space
Hint: Compare x*x + y*y (no square root needed); keep a max-heap of size k.
"""

import copy


def k_closest(points: list[list[int]], k: int) -> list[list[int]]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[1, 3], [-2, 2]], 1), [[-2, 2]]),
        (([[3, 3], [5, -1], [-2, 4]], 2), [[3, 3], [-2, 4]]),
        (([[0, 1], [1, 0]], 2), [[0, 1], [1, 0]]),
        (([[1, 1], [2, 2], [3, 3], [-1, -1]], 2), [[1, 1], [-1, -1]]),
        (([[5, 5]], 1), [[5, 5]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = k_closest(*copy.deepcopy(args))
            ok = sorted(map(list, got)) == sorted(expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  k_closest{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
