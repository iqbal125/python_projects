"""
Maximum Product Subarray  [Medium]  LeetCode #152
https://leetcode.com/problems/maximum-product-subarray/
Pattern: 1D DP (track running max and min)

Prompt:
    Given an integer array nums, find the non-empty contiguous subarray whose elements
    multiply to the largest value, and return that product.

Examples:
    max_product([2, 3, -2, 4]) -> 6   # [2, 3]
    max_product([-2, 0, -1]) -> 0

Constraints:
    - 1 <= len(nums) <= 2 * 10^4
    - -10 <= nums[i] <= 10
    - the product of any subarray fits in a 32-bit integer

Target complexity: O(n) time, O(1) space
Hint: A negative number flips the smallest product into the largest - keep both.
"""


def max_product(nums: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([2, 3, -2, 4],), 6),
        (([-2, 0, -1],), 0),
        (([-2],), -2),
        (([-2, 3, -4],), 24),
        (([0, 2],), 2),
        (([-1, -3, -10, 0, 60],), 60),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = max_product(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  max_product{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
