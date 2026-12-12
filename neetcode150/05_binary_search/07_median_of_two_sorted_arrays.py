"""
Median of Two Sorted Arrays  [Hard]  LeetCode #4
https://leetcode.com/problems/median-of-two-sorted-arrays/
Pattern: Binary search on a partition

Prompt:
    `nums1` (length m) and `nums2` (length n) are each sorted ascending. Return the
    median of all m + n values combined, as a float. The required running time is
    O(log(m + n)) - merging is too slow for the intended solution.

Examples:
    find_median_sorted_arrays([1, 3], [2]) -> 2.0
    find_median_sorted_arrays([1, 2], [3, 4]) -> 2.5

Constraints:
    - 0 <= m, n <= 1000
    - 1 <= m + n <= 2000
    - -10^6 <= nums1[i], nums2[i] <= 10^6

Target complexity: O(log(min(m, n))) time, O(1) space
Hint: Binary search a cut in the shorter list so every value left of both cuts <= every value right of them.
"""


def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    pass


# ---------------------------------------------------------------- tests
def run_tests() -> bool:
    cases = [
        (([1, 3], [2]), 2.0),
        (([1, 2], [3, 4]), 2.5),
        (([], [1]), 1.0),
        (([0, 0], [0, 0]), 0.0),
        (([2], []), 2.0),
        (([1, 3, 5], [2, 4, 6, 8]), 4.0),
        (([1, 2], [-1, 3]), 1.5),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = find_median_sorted_arrays(*args)
            ok = got is not None and abs(got - expected) < 1e-6
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  find_median_sorted_arrays{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
