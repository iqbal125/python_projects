"""
Subsets II  [Medium]  LeetCode #90
https://leetcode.com/problems/subsets-ii/
Pattern: Backtracking + sort to skip duplicates

Prompt:
    Like Subsets, but nums may contain DUPLICATES. Return every possible subset
    without repeating any subset (subsets are compared as multisets, so [1, 2]
    and [2, 1] are the same). Any order is fine (tests normalize).

Examples:
    subsets_with_dup([1, 2, 2]) -> [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
    subsets_with_dup([0]) -> [[], [0]]

Constraints:
    - 1 <= len(nums) <= 10
    - -10 <= nums[i] <= 10

Target complexity: O(n * 2^n) time, O(n) extra space
Hint: Sort first; when you decide to skip a value, skip all of its copies too.
"""

import copy


def subsets_with_dup(nums: list[int]) -> list[list[int]]:
    pass


# ---------------------------------------------------------------- tests
def _norm(lists: list[list[int]]) -> list[list[int]]:
    """Order-insensitive form: sort each combination, then sort the outer list."""
    return sorted(sorted(x) for x in lists)


def run_tests() -> bool:
    cases = [
        (([1, 2, 2],), [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]),
        (([0],), [[], [0]]),
        (([4, 4, 4, 1, 4],), [[], [1], [1, 4], [1, 4, 4], [1, 4, 4, 4], [1, 4, 4, 4, 4], [4], [4, 4], [4, 4, 4], [4, 4, 4, 4]]),
        (([2, 1],), [[], [1], [2], [1, 2]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = subsets_with_dup(*copy.deepcopy(args))
            ok = _norm(got) == _norm(expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  subsets_with_dup{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
