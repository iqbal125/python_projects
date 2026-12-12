"""
Longest Consecutive Sequence  [Medium]  LeetCode #128
https://leetcode.com/problems/longest-consecutive-sequence/
Pattern: Hash set (only start from sequence beginnings)

Prompt:
    Given an unsorted list of integers `nums`, return the length of the longest run of
    consecutive integer values (like 4, 5, 6, 7) that can be built from its elements.
    Position in the list doesn't matter and duplicates count only once. Aim for O(n) -
    no sorting.

Examples:
    longest_consecutive([100, 4, 200, 1, 3, 2]) -> 4   # 1, 2, 3, 4
    longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) -> 9

Constraints:
    - 0 <= len(nums) <= 10^5
    - -10^9 <= nums[i] <= 10^9

Target complexity: O(n) time, O(n) space
Hint: Only begin counting at a number whose predecessor (x - 1) is not in the set.
"""


def longest_consecutive(nums: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([100, 4, 200, 1, 3, 2],), 4),
        (([0, 3, 7, 2, 5, 8, 4, 6, 0, 1],), 9),
        (([],), 0),
        (([1, 0, 1, 2],), 3),
        (([9],), 1),
        (([-1, -2, 5, -3],), 3),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = longest_consecutive(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  longest_consecutive{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
