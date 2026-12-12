"""
Binary Search  [Easy]  LeetCode #704
https://leetcode.com/problems/binary-search/
Pattern: Binary search

Prompt:
    `nums` is sorted ascending and its values are distinct. Return the index of `target`
    in `nums`, or -1 if it isn't there. Your solution must run in O(log n).

Examples:
    search([-1, 0, 3, 5, 9, 12], 9) -> 4
    search([-1, 0, 3, 5, 9, 12], 2) -> -1

Constraints:
    - 1 <= len(nums) <= 10^4
    - -10^4 <= nums[i], target <= 10^4
    - nums is sorted, values distinct

Target complexity: O(log n) time, O(1) space
Hint: Compare against the middle element and discard half each step.
"""


def search(nums: list[int], target: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([-1, 0, 3, 5, 9, 12], 9), 4),
        (([-1, 0, 3, 5, 9, 12], 2), -1),
        (([5], 5), 0),
        (([5], -5), -1),
        (([1, 3], 3), 1),
        (([1, 3], 1), 0),
        (([1, 3, 5, 7], 8), -1),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = search(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  search{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
