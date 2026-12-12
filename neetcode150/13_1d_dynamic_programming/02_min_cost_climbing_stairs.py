"""
Min Cost Climbing Stairs  [Easy]  LeetCode #746
https://leetcode.com/problems/min-cost-climbing-stairs/
Pattern: 1D DP (min of two previous states)

Prompt:
    cost[i] is the price you pay when you step off stair i; after paying you may move up
    1 or 2 stairs. You may begin on stair 0 or stair 1 for free. The top is just past the
    last stair. Return the minimum total cost to reach the top.

Examples:
    min_cost_climbing_stairs([10, 15, 20]) -> 15
    min_cost_climbing_stairs([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]) -> 6

Constraints:
    - 2 <= len(cost) <= 1000
    - 0 <= cost[i] <= 999

Target complexity: O(n) time, O(1) space
Hint: Cheapest way to stand on stair i = cost[i] + min(cheapest at i-1, cheapest at i-2).
"""


def min_cost_climbing_stairs(cost: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([10, 15, 20],), 15),
        (([1, 100, 1, 1, 1, 100, 1, 1, 100, 1],), 6),
        (([0, 0],), 0),
        (([5, 3],), 3),
        (([1, 2, 3, 4],), 4),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = min_cost_climbing_stairs(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  min_cost_climbing_stairs{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
