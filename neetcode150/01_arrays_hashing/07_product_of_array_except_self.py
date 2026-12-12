"""
Product of Array Except Self  [Medium]  LeetCode #238
https://leetcode.com/problems/product-of-array-except-self/
Pattern: Prefix / suffix products

Prompt:
    Given a list of integers `nums`, return a list `answer` of the same length where
    answer[i] is the product of every element of `nums` except nums[i]. Do not use
    division.

Examples:
    product_except_self([1, 2, 3, 4]) -> [24, 12, 8, 6]
    product_except_self([-1, 1, 0, -3, 3]) -> [0, 0, 9, 0, 0]

Constraints:
    - 2 <= len(nums) <= 10^5
    - -30 <= nums[i] <= 30
    - Every prefix/suffix product fits in a 32-bit integer

Target complexity: O(n) time, O(1) extra space (the output list doesn't count)
Hint: answer[i] = (product of everything left of i) * (product of everything right of i).
"""


def product_except_self(nums: list[int]) -> list[int]:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3, 4],), [24, 12, 8, 6]),
        (([-1, 1, 0, -3, 3],), [0, 0, 9, 0, 0]),
        (([2, 3],), [3, 2]),
        (([0, 0],), [0, 0]),
        (([5, 0, 2],), [0, 10, 0]),
        (([-2, -3, 4],), [-12, -8, 6]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = product_except_self(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  product_except_self{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
