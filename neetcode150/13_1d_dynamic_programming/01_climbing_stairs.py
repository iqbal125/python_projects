"""
Climbing Stairs  [Easy]  LeetCode #70
https://leetcode.com/problems/climbing-stairs/
Pattern: 1D DP (Fibonacci recurrence)

Prompt:
    You are at the bottom of a staircase with n steps. Each move climbs either 1 or 2
    steps. Return how many different sequences of moves take you exactly to the top.

Examples:
    climb_stairs(2) -> 2      # 1+1, 2
    climb_stairs(3) -> 3      # 1+1+1, 1+2, 2+1

Constraints:
    - 1 <= n <= 45

Target complexity: O(n) time, O(1) space
Hint: The number of ways to reach step i depends only on steps i-1 and i-2.
"""


def climb_stairs(n: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        ((1,), 1),
        ((2,), 2),
        ((3,), 3),
        ((5,), 8),
        ((10,), 89),
        ((45,), 1836311903),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = climb_stairs(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  climb_stairs{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
