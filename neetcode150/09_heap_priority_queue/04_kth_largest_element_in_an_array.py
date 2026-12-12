"""
Kth Largest Element in an Array  [Medium]  LeetCode #215
https://leetcode.com/problems/kth-largest-element-in-an-array/
Pattern: Min-heap of size k (or quickselect)

Prompt:
    Given an integer list nums and an integer k, return the k-th largest element
    in sorted order (not the k-th distinct value). Try not to fully sort.

Examples:
    find_kth_largest([3, 2, 1, 5, 6, 4], 2) -> 5
    find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) -> 4

Constraints:
    - 1 <= k <= len(nums) <= 10^5
    - -10^4 <= nums[i] <= 10^4

Target complexity: O(n log k) time with a heap (O(n) average with quickselect)
Hint: A min-heap holding the k largest values seen so far has the answer at its top.
"""

import copy


def find_kth_largest(nums: list[int], k: int) -> int:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([3, 2, 1, 5, 6, 4], 2), 5),
        (([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4),
        (([1], 1), 1),
        (([-1, -1], 2), -1),
        (([7, 6, 5, 4, 3, 2, 1], 7), 1),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = find_kth_largest(*copy.deepcopy(args))
            ok = got == expected
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  find_kth_largest{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
