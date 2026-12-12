"""
Two Sum  [Easy]  LeetCode #1
https://leetcode.com/problems/two-sum/
Pattern: Hash map (complement lookup)

Prompt:
    Given a list of integers `nums` and an integer `target`, return the indices of the
    two elements (at different positions) whose values add up to `target`. Exactly one
    such pair exists. The two indices may be returned in either order.

Examples:
    two_sum([2, 7, 11, 15], 9) -> [0, 1]
    two_sum([3, 2, 4], 6) -> [1, 2]

Constraints:
    - 2 <= len(nums) <= 10^4
    - -10^9 <= nums[i], target <= 10^9
    - Exactly one valid answer exists; an index can't be used twice

Target complexity: O(n) time, O(n) space
Hint: For each number, which partner would complete the sum - and have you already seen it?
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([2, 7, 11, 15], 9), [0, 1]),
        (([3, 2, 4], 6), [1, 2]),
        (([3, 3], 6), [0, 1]),
        (([-1, -2, -3, -4, -5], -8), [2, 4]),
        (([0, 4, 3, 0], 0), [0, 3]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = two_sum(*args)
            ok = got is not None and sorted(got) == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  two_sum{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
