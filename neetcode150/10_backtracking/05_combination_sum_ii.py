"""
Combination Sum II  [Medium]  LeetCode #40
https://leetcode.com/problems/combination-sum-ii/
Pattern: Backtracking + sort to skip duplicates

Prompt:
    Given candidates (which MAY contain duplicates) and a target, return all
    unique combinations that sum to target where each list ELEMENT is used at
    most once. The result must not contain duplicate combinations.
    Any order is fine (tests normalize); return [] if none exist.

Examples:
    combination_sum2([10, 1, 2, 7, 6, 1, 5], 8) -> [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
    combination_sum2([2, 5, 2, 1, 2], 5) -> [[1, 2, 2], [5]]

Constraints:
    - 1 <= len(candidates) <= 100
    - 1 <= candidates[i] <= 50
    - 1 <= target <= 30

Target complexity: O(2^n) worst case time, O(n) recursion depth
Hint: Sort; at the same recursion level, skip a value equal to the previous one you already tried.
"""

import copy


def combination_sum2(candidates: list[int], target: int) -> list[list[int]]:
    pass


# ---------------------------------------------------------------- tests
def _norm(lists: list[list[int]]) -> list[list[int]]:
    """Order-insensitive form: sort each combination, then sort the outer list."""
    return sorted(sorted(x) for x in lists)


def run_tests() -> bool:
    cases = [
        (([10, 1, 2, 7, 6, 1, 5], 8), [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]),
        (([2, 5, 2, 1, 2], 5), [[1, 2, 2], [5]]),
        (([1], 2), []),
        (([1, 1, 1, 1], 2), [[1, 1]]),
        (([3, 1, 3, 5, 1, 1], 8), [[1, 1, 1, 5], [1, 1, 3, 3], [3, 5]]),
    ]
    passed = 0
    for args, expected in cases:
        try:
            got = combination_sum2(*copy.deepcopy(args))
            ok = _norm(got) == _norm(expected)
        except Exception as e:  # noqa: BLE001
            got, ok = f"{type(e).__name__}: {e}", False
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  combination_sum2{args} -> {got!r}  (expected {expected!r})")
    print(f"\n{passed}/{len(cases)} passed")
    return passed == len(cases)


if __name__ == "__main__":
    run_tests()
