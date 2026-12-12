"""
House Robber II  [Medium]  LeetCode #213
https://leetcode.com/problems/house-robber-ii/
Pattern: 1D DP (split circular array into two linear runs)

Prompt:
    Same as House Robber, but the houses form a circle: the first and last houses are
    also neighbours. No two adjacent houses may both be robbed. Return the maximum
    amount you can take.

Examples:
    rob([2, 3, 2]) -> 3
    rob([1, 2, 3, 1]) -> 4

Constraints:
    - 1 <= len(nums) <= 100
    - 0 <= nums[i] <= 1000

Target complexity: O(n) time, O(1) space
Hint: You can never take both the first and the last house - so solve two linear problems.
"""


def rob(nums: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([2, 3, 2],), 3),
        (([1, 2, 3, 1],), 4),
        (([1, 2, 3],), 3),
        (([5],), 5),
        (([1, 2],), 2),
        (([200, 3, 140, 20, 10],), 340),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = rob(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  rob{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
