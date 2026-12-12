"""
Min Cost to Connect All Points  [Medium]  LeetCode #1584
https://leetcode.com/problems/min-cost-to-connect-all-points/
Pattern: Minimum spanning tree (Prim's with a heap)

Prompt:
    points holds integer coordinates [x, y]. Connecting two points costs their
    Manhattan distance |x1 - x2| + |y1 - y2|. Return the minimum total cost to
    connect all points so that every pair is linked by exactly one simple path
    (i.e. a minimum spanning tree). A single point costs 0.

Examples:
    min_cost_connect_points([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]) -> 20
    min_cost_connect_points([[3, 12], [-2, 5], [-4, 1]]) -> 18

Constraints:
    - 1 <= len(points) <= 1000
    - -10^6 <= x, y <= 10^6, all points distinct

Target complexity: O(n^2 log n) time with Prim + heap, O(n^2) space
Hint: Grow the tree from one point, always adding the cheapest edge to a point not yet in the tree.
"""


def min_cost_connect_points(points: list[list[int]]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]],), 20),
        (([[3, 12], [-2, 5], [-4, 1]],), 18),
        (([[0, 0]],), 0),
        (([[0, 0], [1, 1], [1, 0], [-1, 1]],), 4),
        (([[-1000000, -1000000], [1000000, 1000000]],), 4000000),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = min_cost_connect_points(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  min_cost_connect_points{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
