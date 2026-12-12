"""
Find the Duplicate Number  [Medium]  LeetCode #287
https://leetcode.com/problems/find-the-duplicate-number/
Pattern: Fast & slow pointers on an implicit linked list

Prompt:
    `nums` holds n + 1 integers, each in the range 1..n, so some value must repeat.
    Exactly one value is repeated (it may appear more than twice). Return that value
    without modifying `nums` and using only O(1) extra space.

Examples:
    find_duplicate([1, 3, 4, 2, 2]) -> 2
    find_duplicate([3, 3, 3, 3, 3]) -> 3

Constraints:
    - 1 <= n <= 10^5
    - len(nums) == n + 1
    - 1 <= nums[i] <= n
    - Exactly one value appears more than once

Target complexity: O(n) time, O(1) space
Hint: Treat i -> nums[i] as next pointers; the duplicate is where the cycle begins.
"""


def find_duplicate(nums: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 3, 4, 2, 2],), 2),
        (([3, 1, 3, 4, 2],), 3),
        (([3, 3, 3, 3, 3],), 3),
        (([1, 1],), 1),
        (([2, 5, 9, 6, 9, 3, 8, 9, 7, 1],), 9),
        (([1, 4, 4, 2, 4],), 4),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = find_duplicate(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  find_duplicate{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
