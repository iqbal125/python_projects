"""
Single Number  [Easy]  LeetCode #136
https://leetcode.com/problems/single-number/
Pattern: XOR cancellation

Prompt:
    In a non-empty integer array, every value appears exactly twice except for one value
    that appears once. Return that single value using linear time and constant extra
    space.

Examples:
    single_number([2, 2, 1]) -> 1
    single_number([4, 1, 2, 1, 2]) -> 4

Constraints:
    - 1 <= len(nums) <= 3 * 10^4
    - -3 * 10^4 <= nums[i] <= 3 * 10^4
    - exactly one element appears once; all others appear twice

Target complexity: O(n) time, O(1) space
Hint: a ^ a == 0 and a ^ 0 == a.
"""


def single_number(nums: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([2, 2, 1],), 1),
        (([4, 1, 2, 1, 2],), 4),
        (([1],), 1),
        (([-1, -1, -2],), -2),
        (([0, 7, 7],), 0),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = single_number(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  single_number{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
