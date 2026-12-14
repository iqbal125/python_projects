"""
Contains Duplicate  [Easy]  LeetCode #217
https://leetcode.com/problems/contains-duplicate/
Pattern: Hash set (seen-before check)

Prompt:
    Given a list of integers `nums`, return True if any value appears two or more times,
    and False if every element is distinct.

Examples:
    contains_duplicate([1, 2, 3, 1]) -> True
    contains_duplicate([1, 2, 3, 4]) -> False

Constraints:
    - 1 <= len(nums) <= 10^5
    - -10^9 <= nums[i] <= 10^9

Target complexity: O(n) time, O(n) space
Hint: Remember what you've already seen as you scan.
"""


def contains_duplicate(nums: list[int]) -> bool:
    seen = set()
    
    for i in nums:
        if i in seen:
            return True
        else: 
            seen.add(i)
    
    return False




# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 2, 3, 1],), True),
        (([1, 2, 3, 4],), False),
        (([1, 1, 1, 3, 3, 4, 3, 2, 4, 2],), True),
        (([7],), False),
        (([-1, -2, -3, -1],), True),
        (([0, 1000000000, -1000000000],), False),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = contains_duplicate(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  contains_duplicate{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
