"""
Find Minimum in Rotated Sorted Array  [Medium]  LeetCode #153
https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
Pattern: Binary search (rotated array)

Prompt:
    A list of distinct integers sorted ascending was rotated between 1 and n times (for
    example [0, 1, 2, 4, 5, 6, 7] might become [4, 5, 6, 7, 0, 1, 2]; rotating n times
    gives back the original). Return the smallest element in O(log n) time.

Examples:
    find_min([3, 4, 5, 1, 2]) -> 1
    find_min([11, 13, 15, 17]) -> 11

Constraints:
    - 1 <= len(nums) <= 5000
    - -5000 <= nums[i] <= 5000
    - All values are distinct

Target complexity: O(log n) time, O(1) space
Hint: Compare nums[mid] with nums[right] to tell which half contains the drop.
"""


def find_min(nums: list[int]) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([3, 4, 5, 1, 2],), 1),
        (([4, 5, 6, 7, 0, 1, 2],), 0),
        (([11, 13, 15, 17],), 11),
        (([1],), 1),
        (([2, 1],), 1),
        (([5, 1, 2, 3, 4],), 1),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = find_min(*args)
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  find_min{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
