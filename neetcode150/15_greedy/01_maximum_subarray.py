"""
Maximum Subarray  [Medium]  LeetCode #53
https://leetcode.com/problems/maximum-subarray/
Pattern: Kadane's algorithm

Prompt:
    Given an integer array nums, return the largest sum of any non-empty contiguous
    subarray.

Examples:
    max_sub_array([-2, 1, -3, 4, -1, 2, 1, -5, 4]) -> 6   # [4, -1, 2, 1]
    max_sub_array([1]) -> 1

Constraints:
    - 1 <= len(nums) <= 10^5
    - -10^4 <= nums[i] <= 10^4

Target complexity: O(n) time, O(1) space
Hint: If the running sum goes negative, it can only hurt what comes next - drop it.
"""


def max_sub_array(nums: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([-2, 1, -3, 4, -1, 2, 1, -5, 4],), 6),
        (([1],), 1),
        (([5, 4, -1, 7, 8],), 23),
        (([-3, -1, -2],), -1),
        (([-1],), -1),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = max_sub_array(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  max_sub_array{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
