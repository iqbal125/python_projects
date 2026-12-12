"""
Partition Equal Subset Sum  [Medium]  LeetCode #416
https://leetcode.com/problems/partition-equal-subset-sum/
Pattern: 0/1 knapsack (subset sum)

Prompt:
    Given an array of positive integers, return True if it can be split into two groups
    (every element in exactly one group) whose sums are equal, otherwise False.

Examples:
    can_partition([1, 5, 11, 5]) -> True    # [1, 5, 5] and [11]
    can_partition([1, 2, 3, 5]) -> False

Constraints:
    - 1 <= len(nums) <= 200
    - 1 <= nums[i] <= 100

Target complexity: O(n * sum) time, O(sum) space
Hint: If the total is odd it's impossible; otherwise ask whether some subset hits total / 2.
"""


def can_partition(nums: list[int]) -> bool:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 5, 11, 5],), True),
        (([1, 2, 3, 5],), False),
        (([1],), False),
        (([2, 2],), True),
        (([1, 2, 5],), False),
        (([3, 3, 3, 4, 5],), True),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = can_partition(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  can_partition{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
