"""
Search in Rotated Sorted Array  [Medium]  LeetCode #33
https://leetcode.com/problems/search-in-rotated-sorted-array/
Pattern: Binary search (identify the sorted half)

Prompt:
    `nums` was sorted ascending with distinct values and then possibly rotated around an
    unknown pivot (e.g. [0, 1, 2, 4, 5, 6, 7] -> [4, 5, 6, 7, 0, 1, 2]). Return the
    index of `target`, or -1 if it's absent. Must run in O(log n).

Examples:
    search_rotated([4, 5, 6, 7, 0, 1, 2], 0) -> 4
    search_rotated([4, 5, 6, 7, 0, 1, 2], 3) -> -1

Constraints:
    - 1 <= len(nums) <= 5000
    - -10^4 <= nums[i], target <= 10^4
    - All values are distinct

Target complexity: O(log n) time, O(1) space
Hint: Around any mid, at least one half is sorted - check whether target falls inside that half.
"""


def search_rotated(nums: list[int], target: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([4, 5, 6, 7, 0, 1, 2], 0), 4),
        (([4, 5, 6, 7, 0, 1, 2], 3), -1),
        (([1], 0), -1),
        (([1], 1), 0),
        (([3, 1], 1), 1),
        (([5, 1, 3], 5), 0),
        (([1, 2, 3, 4, 5], 4), 3),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = search_rotated(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  search_rotated{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
