"""
Missing Number  [Easy]  LeetCode #268
https://leetcode.com/problems/missing-number/
Pattern: XOR or Gauss sum

Prompt:
    nums holds n distinct numbers taken from the range 0..n (inclusive), so exactly one
    number from that range is absent. Return the missing number.

Examples:
    missing_number([3, 0, 1]) -> 2
    missing_number([0, 1]) -> 2
    missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) -> 8

Constraints:
    - n == len(nums)
    - 1 <= n <= 10^4
    - 0 <= nums[i] <= n
    - all values are distinct

Target complexity: O(n) time, O(1) space
Hint: XOR every index 0..n with every value; pairs cancel, leaving the missing one.
"""


def missing_number(nums: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([3, 0, 1],), 2),
        (([0, 1],), 2),
        (([9, 6, 4, 2, 3, 5, 7, 0, 1],), 8),
        (([0],), 1),
        (([1],), 0),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = missing_number(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  missing_number{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
