"""
Target Sum  [Medium]  LeetCode #494
https://leetcode.com/problems/target-sum/
Pattern: DP over reachable sums (or subset-sum transform)

Prompt:
    Put either a '+' or a '-' in front of every number in nums, then add them all up.
    Return how many different sign assignments produce exactly target.

Examples:
    find_target_sum_ways([1, 1, 1, 1, 1], 3) -> 5
    find_target_sum_ways([1], 1) -> 1

Constraints:
    - 1 <= len(nums) <= 20
    - 0 <= nums[i] <= 1000
    - 0 <= sum(nums) <= 1000
    - -1000 <= target <= 1000

Target complexity: O(n * sum) time, O(sum) space
Hint: Keep a map from running sum -> number of ways to reach it, processing one number at a time.
"""


def find_target_sum_ways(nums: list[int], target: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 1, 1, 1, 1], 3), 5),
        (([1], 1), 1),
        (([1], 2), 0),
        (([0, 0, 1], 1), 4),
        (([1, 2], -1), 1),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = find_target_sum_ways(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  find_target_sum_ways{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
